#!/usr/bin/env python3
"""Apply a metadata-only repair to an exact licensed upstream source checkout.

Peer reader implementations treat omitted/null membership markers as not explicitly member-only.
An explicit true remains locked; the source's ordinary requests and server-side authorization are unchanged.
No live content access, authentication, URL, request, or reader changes.
"""
import argparse
import json
from pathlib import Path

UPSTREAM = "5bdc0f65862097aa8d07292484f4fe5b90ce7e1b"
SOURCE_ID = "en.hentai2read"
TESTS = r'''
/// Match the sparse membership marker convention observed in independent readers.
/// Preserve an explicit membership restriction; do not alter server-side access.
fn membership_locked(is_members: Option<bool>) -> bool {
    is_members.unwrap_or(false)
}

#[cfg(test)]
mod membership_schema_regression {
    use super::{BookChapter, membership_locked};

    #[test]
    fn absent_or_null_membership_does_not_create_a_false_lock_and_preserves_identity() {
        for fixture in [
            r#"{"number":"1","url":"/fixture/chapter-1"}"#,
            r#"{"number":"1","url":"/fixture/chapter-1","isMembers":null}"#,
        ] {
            let item: BookChapter = serde_json::from_str(fixture).unwrap();
            assert!(item.is_members.is_none());
            assert!(!membership_locked(item.is_members));
            assert_eq!(item.url, "/fixture/chapter-1");
        }
    }

    #[test]
    fn explicit_membership_flags_keep_original_lock_semantics() {
        for (fixture, expected) in [
            (r#"{"number":"1","url":"/fixture/chapter-1","isMembers":true}"#, true),
            (r#"{"number":"1","url":"/fixture/chapter-1","isMembers":false}"#, false),
        ] {
            let item: BookChapter = serde_json::from_str(fixture).unwrap();
            assert_eq!(membership_locked(item.is_members), expected);
        }
    }

    #[test]
    fn incompatible_membership_type_is_not_silently_accepted() {
        let fixture = r#"{"number":"1","url":"/fixture/chapter-1","isMembers":"false"}"#;
        assert!(serde_json::from_str::<BookChapter>(fixture).is_err());
    }
}
'''

def replace_once(text: str, old: str, new: str) -> str:
    if text.count(old) != 1:
        raise ValueError(f"Pinned source shape mismatch: {old!r}")
    return text.replace(old, new, 1)

def patch(source: Path) -> None:
    model = source / "src/models.rs"
    manifest = source / "res/source.json"
    data = json.loads(manifest.read_text(encoding="utf-8"))
    if data["info"]["id"] != SOURCE_ID or data["info"]["version"] != 3:
        raise ValueError("Unexpected source identity or revision")
    text = model.read_text(encoding="utf-8")
    text = replace_once(
        text, "\tpub is_members: bool,",
        "\t/// Omitted markers do not assert a membership restriction; explicit true is locked.\n"
        "\t#[serde(default)]\n\tpub is_members: Option<bool>,",
    )
    text = replace_once(
        text, "\t\t\tlocked: self.is_members,",
        "\t\t\tlocked: membership_locked(self.is_members),",
    )
    # Only write after both guarded substitutions and the version check pass.
    model.write_text(text + TESTS, encoding="utf-8")
    data["info"]["version"] = 5
    manifest.write_text(json.dumps(data, ensure_ascii=False, indent="\t") + "\n", encoding="utf-8")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    patch(parser.parse_args().source)
