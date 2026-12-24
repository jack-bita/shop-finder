# Stage 6 · Price-drop alerts

**Goal:** An email when a chosen product gets cheaper. First in the cut order: start only if stages 1 to 5 are done.
**You'll learn:** jobs that are safe to run twice, email that respects people.

### ALRT-1 · Follow a price
`M` · Claude-led · after FIND-5, OWN-1 · needs A5, A6 · branch `feat/alrt-1-follow`
**Learn:** why a confirmation email protects someone else.
**Build:** `price_alert`; the form on the results page (email, area, distance); the confirmation email; confirm, unsubscribe and renew links that work with no login; deleting what is no longer needed.
**Done when:**
- [ ] Nothing is sent to an address before it is confirmed, except that one email.
- [ ] Unsubscribing takes one tap.
**Tests:** `test_r26_starts_only_after_the_click` · `test_r28_ends_after_90_days` · `test_one_active_alert_per_item_and_place` · `test_unconfirmed_alerts_are_deleted`

### ALRT-2 · The price-drop email
`M` · Jack-led · after ALRT-1 · branch `feat/alrt-2-email`
**Learn:** at least once delivery, and making it look like exactly once.
**Build:** `alert_email`; the job that reads changes with an empty `alerts_checked_at`, works out the lowest fresh price in the circle, and sends when it fell 3% or more; at most one in 7 days; the email in the person's language.
**Done when:**
- [ ] 62,000 to 59,000 sends one email; running the job twice still sends one.
- [ ] A price that rises moves the comparison point up.
- [ ] A trial copy sends nothing.
**Tests:** `test_r27_a_fall_of_3_percent` · `test_r27_a_rise_moves_the_point` · `test_r28_one_email_in_7_days` · `test_job_twice_sends_once` · `test_r7_trials_send_nothing`
