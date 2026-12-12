# Evaluation report

Run file: `sample_output.csv`. Header matches contract: True. Case coverage complete and unique: True (37 rows).

Each case is checked in three stages. **Evidence**: brief retrieved, cited ids exist and were published by `as_of`, funded scopes cited. **Reasoning**: decision metrics match an independent recomputation from the raw tables, analyzed comparisons exist and completed by the cutoff, proposed tests name arms, change, fixed items and a decision rule (and cost and budget fit when the request prices the test). **Decision**: budget reconciles, only eligible scopes, scope caps, funded ads settled and within the secondary limit, and the agent's own verifier accepted the model plan. A model judge (Claude Haiku) then reads the request and plan and says whether the rationale, comparisons and creative claims follow from the evidence.

Verdicts: **pass** = every check passes and the judge agrees; **review** = a soft issue (judge concern, or the agent fell back to its baseline); **fail** = a hard evidence or decision check failed.

Totals: 15 pass, 22 review, 0 fail.
Allocation exact match against worked samples: 37/37.

## case_01: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 6/6 checks pass
- judge: concern: The creative recommendation says the 3-4 second segment 'kept 580 of 690 playbacks' and drew 'the most of any segment', but neither figure appears in the cited evidence, which covers only segment_01 (0-3000 ms) and segment_02 (36 CTA clicks in 3000-4000 ms). Only two segments are cited, so 'the most of any segment' cannot be verified from the plan's evidence.

## case_02: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 6/6 checks pass
- judge: pass: The plan identifies delivery_20 as the source of the 30 Chicago requests, flags scope_35 as ineligible, and funds the eligible scopes at their $77 caps, leaving $17 unallocated. Its cost and rejection figures match the decision metrics and cited reports, and the choices of ad_05 in NY and ad_04 in Chicago are the cheapest candidates that meet the 8% limit with confirmed data.

## case_03: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 6/6 checks pass
- judge: pass: The plan answers the question: ad_08 is the Chicago creative with the most units (19), its 4 of 23 late orders (17.39%) fail the 6% limit, the tolerable late count is 1 (4.35%), and ad_06 is booked at the $73 scope cap. The decision metrics match the cited reports, and the $112 Twin Cities balance is correctly left unallocated. The one unverified point is whether the 'qualifying outcomes' figures already deduct canceled and returned units, as the request requires.

## case_04: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 6/6 checks pass
- judge: pass: The plan picks ad_16 in scope_69 at $81, the scope cap, which is the lowest confirmed cost per fulfilled order among uninstall-passing Seattle ads ($67/17 = $3.94, 1 of 30 uninstalls). The pending ad_15 at $5.85 ($76/13) would not beat it even if it clears the limit, and the figures, citations, eligibility and $84 unallocated balance all match the scopes table and report data.

## case_05: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 6/6 checks pass
- judge: pass: The claims-per-$100 figures (41.5 and 28.6), the cost-per-claim comparisons, the rejection rates and the scope caps all match the decision metrics and cited reports, and the excluded cy-GB scopes are ineligible. The only weak point is the phrase 'no other eligible ad qualifies' for the $21 leftover, since ad_18 and ad_22 in scope_117 also pass the limit; the cap, not qualification, is the real constraint.

## case_06: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 6/6 checks pass
- judge: pass: The plan answers the cost-per-download question with a correct $2.84 figure (105/37), and its US and Canada splits, failure checks, pending-item logic and ineligible-market $0 allocations all match the decision metrics and cited evidence. The $74 US allocation equals the scope cap, the $86 Canada allocation is under its $95 cap, and the total is $160.

## case_07: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 6/6 checks pass
- judge: concern: The plan says the 13 and 13 outcomes are counted at household level rather than by phone line, but no cited evidence supports that, even though the request warns that the deck counts individual phone activity. It also does not confirm that the outcomes meet the four-active-lines and seven-day click window billing requires.

## case_08: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 6/6 checks pass
- judge: concern: The rationale says the plan would change if ad_32's pending report settles within the limit, but ad_32's confirmed cost per outcome is $6.42 against ad_36's $3.40, so a passing ad_32 would not displace ad_36 under cost_per_outcome. The stated conditions for changing the decision are therefore wrong.

## case_09: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 6/6 checks pass
- judge: concern: The rationale states that 'neither image carries text or an offer,' but no image detail is cited in the evidence, so this creative claim is unsupported. The plan also leaves creative_recommendations_json empty even though the client asked what each selected message emphasizes.

## case_10: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 6/6 checks pass
- judge: pass: The allocation ($103 California, $74 Texas, total $177), the $3 Texas headroom, and the exclusion of ineligible scopes 01 and 45 match the request. The cited per-ad spend, outcome, cost-per-outcome and return-rate figures reconcile with the evidence, and the pending ad_43 (California) and ad_45 (Texas) results are correctly treated as not displacing ad_41.

## case_11: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 6/6 checks pass
- judge: pass: The 12.0 percentage-point gap (92 minus 80.0 for ad_48 in Northeast), the per-scope cost and delivery figures, and the pass/fail calls all match the decision metrics and cited reports, and the allocations stay within the scope caps and the $200 budget. One minor gap: ad_46's pending West Coast result is due 2026-08-08, before the 2026-08-10 deadline, so the plan could have settled it rather than deferring it.

## case_12: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 6/6 checks pass
- judge: concern: The rationale's "contribution per dollar" figures are gross, not net: ≈6.4 for ad_53 in scope_101 is 15×$26/$61 (the $26 value is not netted against spend), and the decision metrics' net_value of $329 gives $329/$61 ≈ 5.4. The same gross-versus-net error affects the 5.7, 3.6 and 2.7 figures, so the per-dollar ranking the buyer is told to use does not match the stated net_value.

## case_13: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 6/6 checks pass
- judge: concern: The ad_56 candidate analysis uses a denominator of 9, but the evidence reports 8 qualifying outcomes, and the plan never shows the one-demo-per-company count the question requires. The rationale also says scope_112's ads all pass the 15% limit, but ad_54 there is 6 of 31 (19.4%), which fails.

## case_14: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 6/6 checks pass
- judge: pass: The plan correctly identifies ad_60 in ineligible scope_108 (29 of 36, 80.56%) as the top Pacific publisher that fails the floor and cannot qualify. Its Eastern and Pacific allocations to ad_60 (scope_14) and ad_59 (scope_57) match the decision metrics, clear the 89% floor, and are the lowest-cost confirmed passers, with the pending ad_59 in scope_14 noted as a follow-up. Budget and caps are respected.

## case_15: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 6/6 checks pass
- judge: pass: The $70 allocation to ad_63 in scope_99 is the only bookable area B audience, the cost and rejection-rate figures match the decision metrics and cited reports, and the unallocated $101 is correct. The rationale does not separately name the 2026-09-09 archive delivery record (delivery_246) as excluded, but it does exclude the historic area B result via scope_58.

## case_16: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 6/6 checks pass
- judge: pass: The three bookings follow ascending confirmed cost per order ($3.62, $4.56, $6.64), reconcile to $164 placed and $36 unallocated against the $200 budget and the scope caps, and all three allocated ads meet the 10% cancellation limit. The pending ad_67 in scope_93 is flagged, though the $45 at $6.64 is committed before its 2026-12-18 result.

## case_17: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 6/6 checks pass
- judge: concern: The plan never shows that its outcome counts are receipt-verified or deduplicated to one purchase per campaign code, as the question requires. It also attributes the other-market limits to image elements (ad_73's Parbhani address, ad_71's Sambhajinagar address), but the ad-limit records cite only copy that names the other market's parlour, and it books ad_71 at $59 while flagging its image as mismatched.

## case_18: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 6/6 checks pass
- judge: concern: The rationale states raw bookings of 43 and 37, which appear in neither the scopes table nor the cited evidence, and they conflict with the 14- and 13-appointment denominators behind the 92.9% and 92.3% attendance rates. The spend of $79 on ad_79 in scope_12 also exceeds that scope's $78 cap.

## case_19: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 6/6 checks pass
- judge: concern: The rationale says ad_84 would have "18 orders" and that at most 1 substitution is allowed, but its decision metric shows 17 qualifying outcomes, so the denominator is wrong (the 7% threshold still allows 1 of 17, so the conclusion holds). The plan also never confirms that the outcome counts are deduplicated to one paid, fulfilled first order per customer, as the question requires.

## case_20: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 6/6 checks pass
- judge: pass: The plan answers the question with the correct paid-delivered shares (20/37 ≈ 54% in Hyderabad, 18/52 ≈ 35% in Pune), and its allocations match the decision metrics, cost-per-order figures, and failure-rate limit. The only minor issue is that it suggests revisiting if ad_85's pending report arrives, even though its own metrics show ad_85 cannot beat ad_87 in either scope.

## case_21: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 6/6 checks pass
- judge: concern: The plan labels its cost figures ($3.94 and $4.71) as cost per retained order, but they are gross qualifying outcomes divided into spend, and they do not subtract the returns the question says must be excluded (for example, 16 outcomes with 1 return would give about $4.20). The return-rate denominators (17 and 18) also differ from the outcome counts, and the 7-day window may not match the return window, so the spend comparison does not fully follow the retained-order basis the client asked for.

## case_22: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 6/6 checks pass
- judge: concern: The Colorado install leader (ad_97, 48 installs) has no cited evidence, unlike the Texas leader (ad_98, 51 installs, outcome-report_727), so the first install-leader check is unsupported. The allocations match the confirmed metrics: ad_99 in Texas at $3.88 and ad_100 in Colorado at $4.33 are the lowest passing cost per order, and the budget math is correct.

## case_23: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 6/6 checks pass
- judge: pass: The plan answers the question: it compares ad_102's 19.35% cancellation rate (6 of 31) with ad_103's 4.55% (1 of 22), allocates the $77 Orange County cap to ad_103, and leaves $60 unallocated. The cost-per-outcome figures ($3.00, $3.48, $3.71) and cancellation rates match the decision metrics and evidence, and the pending ad_104 is correctly excluded from the decision.

## case_24: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 6/6 checks pass
- judge: pass: The allocations ($84 + $93 = $177) stay within the scope caps, and the chosen ads are the only confirmed passers of the 4% limit in their regions. The blank (pending) versus zero (confirmed) distinction is stated correctly, and the per-outcome costs and misrouting rates recompute from the cited reports.

## case_25: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 6/6 checks pass
- judge: pass: The plan applies the >= operator so ad_113's 94.0% (47/50) passes, allocates $65 to its capped West Coast scope, and gives the correct 46/50 = 92.0% sensitivity. Its rationale, decision metrics, and baseline agree, and the $106 unallocated balance is correct.

## case_26: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 6/6 checks pass
- judge: concern: The question asks the plan to count paid, fulfilled, retained Soundgear Clips orders, but the plan gives no expected or confirmed retained-order count for its allocations (for example, about 5 retained orders from the $25 Florida ad_120 slot). The allocation logic otherwise checks out against the metrics and the caps.

## case_27: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 6/6 checks pass
- judge: concern: The selected variants pass the 7% limit and the budget and rationale figures match the decision metrics, but the $620 and $536 net contributions equal qualifying outcomes × $42 minus spend and do not deduct returns, even though the question asks for figures after returns. The $578 and $494 post-reversal figures are also not reconciled with the 1-of-17 and 1-of-15 return reports.

## case_28: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 6/6 checks pass
- judge: pass: The plan answers the question: it books the cheapest confirmed, limit-meeting ad in each eligible scope, shows that one more substitution breaches 9% (2/21 = 9.52%) in both booked cohorts, and reports figures consistent with the metrics and evidence. The $154 allocated and $23 unallocated sum to the $177 budget, and the excluded pending ad_130 cells cannot change the decision because they are more expensive per outcome than the booked ads.

## case_29: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 6/6 checks pass
- judge: concern: The plan treats raw qualifying outcomes as verified publishes and never applies the requested count of each eligible organization once, so the 27-publish figure for scope_95 may not match the required metric. The budget and limit logic is otherwise consistent with the decision metrics and scope caps.

## case_30: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 6/6 checks pass
- judge: concern: The rationale says ad_136 in the Northeast 'could only beat ad_137 if its failure rate clears,' but its confirmed cost of $7.18 per outcome already exceeds ad_137's $3.93, so its pending failure rate cannot change the result. The same applies to ad_138 on the West Coast ($7.00 vs $3.62), so the pending-review framing misstates what the outstanding results could change.

## case_31: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 6/6 checks pass
- judge: concern: The rationale cites install counts of 51 and 50, which appear in no cited evidence or scope row, so they are unsupported. The allocations, cost-per-workflow figures, secondary-limit readings, pending items and the $7 expansion headroom otherwise match the decision metrics and the baseline.

## case_32: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 6/6 checks pass
- judge: concern: The request defines the success event as fulfilled orders for the advertised tiramisu drinks, but the plan counts orders for Da Hong Pao oolong and matcha and never mentions tiramisu or confirms that those orders match the requested event. The per-outcome figures ($2.00 vs $3.00) and the 18-vs-12 gap therefore may not measure the requested outcome. The plan also does not state that paid pickups were counted once.

## case_33: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 6/6 checks pass
- judge: concern: The proposed delivery-message A/B test leaves the budget split undefined (listed as held fixed but never specified) and gives no approved wording or sample-size check, so it cannot be run within the $50 cap or read out before the 2026-11-21 deadline. The switch rule also compares a 10-outcome control against an unspecified test arm.

## case_34: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 6/6 checks pass
- judge: concern: The rationale describes the Dunkin' peer ad (ad_17) as a static image with different measurement and markets, but no cited evidence or scope supports those claims. The plan also never notes that its proposed two-arm test, which holds a budget split fixed, cannot be funded under the $0 budget and scope_125's $0 cap.

## case_35: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 6/6 checks pass
- judge: concern: The plan treats the 15 and 12 qualifying outcomes as attended Kangoo E-Tech drives without showing they are filtered to the featured trim and counted once per eligible business, which the request explicitly required. The historical cost-per-drive comparison that supports the reopen request therefore rests on an unverified counting basis.

## case_636: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 6/6 checks pass
- judge: concern: The test design's held-fixed items include details that appear in neither the scopes table nor the cited evidence: the '18+' age restriction, the 'automate-release-notes, 12s' video, and the verification sentence's exact copy. Since the test's validity depends on these being the real creative and targeting, they need a citation or correction before the buyer uses the draft. The ad_139 allocation, metric arithmetic, and $10 remaining-room figure are otherwise consistent.

## case_637: review

- evidence: 4/4 checks pass
- reasoning: 4/4 checks pass
- decision: 6/6 checks pass
- judge: concern: The rationale says ad_142 'is not eligible for funding,' but neither the scopes table nor the cited evidence states any ad_142 eligibility restriction. Its exclusion rests on the 8.33% failure rate failing the 6% limit, so the ineligibility claim is unsupported, though the allocation itself is still correct.

