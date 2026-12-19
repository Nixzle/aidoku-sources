#!/usr/bin/env python3
"""Apply a metadata-only repair to an exact licensed upstream source checkout.

Missing/null membership status is unknown, never an unlocked chapter.
No live content access, authentication, URL, request, or reader changes.
"""
import argparse
import json
from pathlib import Path

UPSTREAM = "5bdc0f65862097aa8d07292484f4fe5b90ce7e1b"
SOURCE_ID = "en.hentai2read"
TESTS = r'''
#[cfg(test)]
mod membership_schema_regression {
    use super::BookChapter;

    #[test]
    fn absent_or_null_membership_is_locked_and_preserves_chapter_identity() {
        for fixture in [
            r#"{"number":"1","url":"/fixture/chapter-1"}"#,
            r#"{"number":"1","url":"/fixture/chapter-1","isMembers":null}"#,
        ] {
            let item: BookChapter = serde_json::from_str(fixture).unwrap();
            assert!(item.is_members.is_none());
            let chapter = item.into_chapter("Fixture");
            assert!(chapter.locked);
            assert_eq!(chapter.key, "/fixture/chapter-1");
        }
    }

    #[test]
    fn explicit_membership_flags_keep_original_lock_semantics() {
        for (fixture, expected) in [
            (r#"{"number":"1","url":"/fixture/chapter-1","isMembers":true}"#, true),
            (r#"{"number":"1","url":"/fixture/chapter-1","isMembers":false}"#, false),
        ] {
            let item: BookChapter = serde_json::from_str(fixture).unwrap();
            assert_eq!(item.into_chapter("Fixture").locked, expected);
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
        "\t/// Missing access metadata must not imply unrestricted access.\n"
        "\t#[serde(default)]\n\tpub is_members: Option<bool>,",
    )
    text = replace_once(
        text, "\t\t\tlocked: self.is_members,",
        "\t\t\tlocked: self.is_members.unwrap_or(true),",
    )
    # Only write after both guarded substitutions and the version check pass.
    model.write_text(text + TESTS, encoding="utf-8")
    data["info"]["version"] = 4
    manifest.write_text(json.dumps(data, ensure_ascii=False, indent="\t") + "\n", encoding="utf-8")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    patch(parser.parse_args().source)
