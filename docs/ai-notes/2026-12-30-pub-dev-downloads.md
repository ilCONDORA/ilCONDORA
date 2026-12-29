# Downloads from pub.dev

**Date:** 2026-12-30

## Question

Can the README show the downloads of the packages, both of the last 30 days and since the first version, in a simple way?

## Answer (summary)

- **Last 30 days: yes, with a badge.** A README cannot read data, it can only show images. The badge is an image that shields.io makes with the current number.
- **Since the first version: no.** pub.dev publishes only the last 52 weeks, so older downloads cannot be read.
- **For `dynamic_path_url_strategy` the total is written by hand:** "more than 30,000 times". On 2026-12-30 the last 52 weeks alone were 30,956. A total can only grow, so the sentence stays true even if nobody updates it.

## How to add the badge to another package

Replace `PACKAGE_NAME` in both places:

```markdown
[![Downloads in the last 30 days](https://img.shields.io/pub/dm/PACKAGE_NAME?label=downloads&color=123f7a)](https://pub.dev/packages/PACKAGE_NAME/score)
```

`123f7a` is the blue of the banner.

## Good to know

- shields.io is the only external service of the page. If it stops, only the two badges disappear.
- A GitHub Action that writes the numbers in the README was considered, but it is too much work for one number.
- To see the last 52 weeks: `https://pub.dev/api/packages/PACKAGE_NAME/metrics`, in the list `totalWeeklyDownloads`.
