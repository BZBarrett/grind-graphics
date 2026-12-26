# Slide kinds and the outline format

`scripts/build_deck.py` turns one JSON file into an editable deck. `assets/demo.json` is a full example with every kind marked *.

```json
{
  "meta": {
    "title": "Full talk title", "subtitle": "One line", "authors": "First Author, Second Author", "speaker": "First Author",
    "affiliation": "Lab, University", "event": "Conference", "date": "May 2027", "short": "Short title for the footer",
    "sections": ["Question", "Method", "Results", "Outlook"]
  },
  "slides": [ { "kind": "cover", "image": "cover.png", "alt": "What the picture shows", "notes": "What you say" } ]
}
```

Every slide takes `title`, `notes` and `section`. Picture paths are relative to the JSON file. Icon names are the keys in `assets/icons.json`.

| Kind | Use it for | Fields |
|---|---|---|
| `cover` * | Opening | from `meta`, plus `image` and `alt`, or `icon` |
| `statement` * | The question, a turning point, one strong sentence | `text`, `sub`, `icon` |
| `section` | Start of a part in talks over 20 minutes | `title`, `number`, `sub` |
| `points` * | Two to four parallel ideas | `items`: `head`, `text`, `icon`. Optional `image`, `alt` |
| `steps` * | A method or process in order, up to five steps | `steps`: `head`, `text`, `icon`. Optional `note` |
| `chart` * | A result from numbers, as a native chart | `chart`: `type` (`column`, `bar`, `line`, `stacked`), `categories`, `series` (`name`, `values`), `unit`, `highlight`, `min`, `max`, `format`. Plus `takeaway` (text, or `value` and `text`), `source`, `alt` |
| `figure` * | A figure or map you already have | `image`, `alt`, `source`. Optional `side`: up to three `head`, `text` |
| `picture` | A photo or map that fills the slide | `image`, `alt`, `title`, `caption` |
| `compare` * | Two options, before and after, ours and theirs | `left` and `right`: `head`, `items`, `icon`. Optional `winner`, `verdict` |
| `stats` * | One to three numbers | `stats`: `value`, `label`. Optional `note` for the interval and n |
| `table` * | Exact values, up to six rows and five columns | `header`, `rows`, `highlight` (row number from 0), `source` |
| `equation` * | One model with its terms explained | `equation`, `terms`: `symbol`, `meaning` |
| `timeline` * | Project plan or history, up to five points | `events`: `when`, `head`, `text`, `now` |
| `quote` * | A person's words or a passage | `text`, `source`, `comment` |
| `takeaways` * | The last content slide | `items`: up to three `head`, `text` |
| `closing` * | Contact, links, references during questions | `items`, `contact`, `links`, `refs` |
| `references` | Full list, in the backup | `items` |

## Choosing a kind

- Start from the message of the slide, then pick the kind that proves it. If nothing on the slide proves the title, change the title or drop the slide.
- Do not use the same kind more than twice in a row.
- For error bars, small multiples, maps, networks or anything a native chart cannot draw, make the figure in code in the matching look (see SKILL.md) and place it with `figure`.
- Numbers in `values` must come from the person's files. If they are placeholders, write "Simulated data" in `source`.

## Limits that keep slides readable

Title: 12 words. Items: three words for the head, eight for the text. Takeaway text: 12 words. Table cells: three words. The builder shrinks text to 14 pt at the least and then prints a `CHECK` line. Cut words when you see one.
