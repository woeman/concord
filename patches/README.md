# Changes the real games would need

Nothing here has been sent anywhere. The link works **without any of these**: Concord adds its scripts as it opens each game. These are the smallest changes that would make the join permanent, or fix something found on the way. Each was checked to apply cleanly to the version named in `docs/LINK.md`. The buttons have not been looked at on the page.

| Patch | Game | What it does | Worth it? |
|---|---|---|---|
| `vassalia-narrow-window.patch` | Vassalia | **A real bug, seen on Vassalia's own page.** In a window 860 px wide or less, the turn panel stretches 640 px down the board. Two lines of style | Yes, on its own merits |
| `vassalia-notices.patch` | Vassalia | **A real fault, seen on Vassalia's own page.** With a province card open, the round summary stands on the card, and in a window 860 px wide or less the card, the summary and the hint all cover End turn. Style only. Includes the narrow window fix above, so apply one or the other | Yes, on its own merits |
| `agora-plaque-off-the-shop.patch` | Agora | **A real fault, seen on Agora's own page.** After a fight the philosopher's plaque stays about six seconds over the reserves, the gold and Roll, and in a window wider than 760 px over the first shop cards. It now steps aside when the shop is back. The Recap still has the account. One line of style | Yes, on its own merits |
| `vassalia-concord-button.patch` | Vassalia | A way into Concord from the title | When Concord is ready to show |
| `agora-concord-button.patch` | Agora | The same | The same |
| `yew-concord-button.patch` | Yew | The same | The same |
| `agora-match-event.patch` | Agora | Says when a match has been made, and hands it over. Concord now catches the match by a trick that would break if the code around it moved | If Concord stays |

Apply one with `git apply path/to/file.patch` inside that game's folder.
