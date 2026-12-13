# Evaluation report

Run file: `output.csv`. Header matches contract: True. Case coverage complete and unique: True (500 rows).

Each case is checked in three stages. **Evidence**: brief retrieved, cited ids exist and were published by `as_of`, funded scopes cited. **Reasoning**: decision metrics match an independent recomputation from the raw tables, analyzed comparisons exist and completed by the cutoff, proposed tests name arms, change, fixed items and a decision rule (and cost and budget fit when the request prices the test). **Decision**: budget reconciles, only eligible scopes, scope caps, funded ads settled and within the secondary limit, and the agent's own verifier accepted the model plan. A model judge (Claude Haiku) then reads the request and plan and says whether the rationale, comparisons and creative claims follow from the evidence.

Verdicts: **pass** = every check passes and the judge agrees; **review** = a soft issue (judge concern, or the agent fell back to its baseline); **fail** = a hard evidence or decision check failed.

Totals: 243 pass, 257 review, 0 fail.

## case_36: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The ranking is correct: ad_09 yields about $4.59 contribution per dollar versus about $4.18 for ad_11, the 26-unit and $572 projections check out, and both ads meet the 6% late-fulfillment limit against the cited secondary reports. The only minor gap is the unsourced claim that ad_10 is a Best Buy peer ad, which doesn't affect the decision.

## case_37: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question with ad_98 in both approved scopes at each scope cap ($65 and $35), and the $30 remainder is justified because no further capacity is supported. The stated metrics match the evidence: 154/$1045 gives $6.79, 88/1112 gives 7.91% uninstall, and 55/$1110.34 gives $20.19. Both ads meet the 10% uninstall limit, and the baseline matches the plan.

## case_38: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question by allocating the full $145 to ad_67 in eligible scope_329, and its numbers check out: $1,007.36/384 ≈ $2.62 and $1,007.36/304 ≈ $3.31, with 82/1025 = 8.0% meeting the <=8% limit and ad_68 at 6.0%. Scope_330 is correctly excluded as ineligible, and the baseline matches the plan.

## case_41: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers both parts of the question: the opening-line edit is credited only within the isolated A/B test (Greater London, Facebook feed, iOS, 2026-11-23), and repeating it elsewhere needs a new eligible test. The cited numbers check out (8.64 and 3.80 per claim, 7.27% and 6.86% rejection rates, 2.3x claims), and the $135 allocation respects the budget, scope cap, and 8% limit. Minor gaps remain: the Lindt peer-ad reference and the gift_claim_started counts are not traceable to any provided evidence, though neither affects the decision.

## case_43: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the commit question, and its cost per outcome ($4.15 vs $7.54), outcome counts (20 and 11, both above the 9 minimum), and return rates (7.14% and 7.41%, both within the 10% limit) all match the decision metrics and evidence. The full $160 stays within the scope cap and matches the baseline.

## case_44: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan leads with ad_50, which gives the higher contribution per dollar ($22 / $3.88 ≈ 5.68 vs $25 / $4.84 ≈ 5.16), and its metrics, rationale, and projections agree. The $125 allocation respects the scope cap, and both ads meet the 8% late-delivery limit. The product label "Cozy Cottage" for ad_50 has no cited source, but it does not affect the decision.

## case_46: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale says the scope_1083 result was delivered on 2026-03-03, but no cited evidence gives that date (outcome-report_4124 and secondary-report_2031 have no date, and delivery_1960 is 2026-03-31). The allocation to ad_58 in scope_1082 still holds on eligibility and the metrics, but the stated timing is unsupported.

## case_47: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers both parts of the question: the opening-line credit holds only for US Eastern (scope_177), and US Pacific (scope_178) needs its own test. Its cost-per-outcome, failure-rate and budget figures match the decision metrics and evidence, and the ad_162 allocation matches the baseline with a stated reason.

## case_48: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The comparison says booked-demo counts were 'not higher for arm B (145 vs 186),' but the numbers show arm B higher if the order is A then B, so the finding contradicts its own data. The plan also describes a single-day test while the no-show rates are 'over 3 days,' and it never confirms the one-attended-demo-per-company count the question asked for.

## case_49: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the scope question, and its cost-per-outcome figures ($5.98 and $8.70), invalid-code rates (7.59% and 6.76%) and the $6.84 figure for ineligible scope_669 all match the cited spend and outcome counts. It also correctly declines to credit the ad itself, since ad and scope are confounded.

## case_50: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The test readout lands on Jan 31 (Jan 28 start, 1 delivery day, 2 review days), but the decision_deadline is Jan 30. The plan still marks fits_deadline as true and says the result is 'in time for the deadline,' which contradicts the stated deadline. The budget math, the rejection-limit reasoning and the choice to keep ad_01 in New York are otherwise consistent with the metrics.

## case_52: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan funds ad_71 for $150 on the strength of its historical $7.34 result, but that result came from the uncropped image with the original copy. The recommended execution adds the cropped render and the new "In Panchvati, Nashik?" caption, which the plan itself says past results don't cover. The plan doesn't reconcile this with its refusal to credit any new opening line.

## case_54: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan books the only block that fits the $160 budget and the one-block rule, and its projections check out: ad_41 gives 150/1453.08 × 108 = 11.15 → 11 and ad_42 gives 71/1453.08 × 156 = 7.62 → 7. Both return rates match the secondary reports and pass the ≤10% limit, and the baseline split is correctly rejected as a partial block.

## case_55: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The allocation, $5.28 cost per outcome, 5.31% failed-delivery rate and $60 cap all check out against the cited reports. However, the creative hypothesis rests on ad_47 using a 'Download' CTA and cost/capacity copy, and no cited evidence or copy line supports that, while the plan also relabels the 725 denominator as 'guide form submissions'.

## case_57: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers both questions: delivery_1967 is rejected as a benchmark because it is ineligible and has no outcome or transfer-failure data, and the full $145 goes to ad_28 in the only eligible scope. The cited figures check out (ad_28 $428.28/84 = $5.10, ad_29 $6.30, failure rate 12/180 = 6.67%, within the 10% limit), and the baseline matches.

## case_58: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The decision to fund ad_131 and hold ad_184 pending the 2026-09-01 verified count is consistent with the decision metrics, the cost and failure arithmetic checks out, and the eligibility exclusions are correct. The main gap is minor: the comparison states arm_02 ran on 'the same 35,519 impressions', but no cited evidence supports that for deliveries 698 and 699.

## case_59: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The decision_metrics net_value figures ($447.8 for ad_101, $361.8 for ad_102) equal full-history outcomes times contribution minus full spend, with no $0.55 incentive subtracted and no reservation-level projection. They conflict with the rationale's $46.65 and $26.00 and go unreconciled, although the ad_101 choice still holds under the requested method.

## case_60: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The $150 allocation to ad_71 in scope_343 is correct: the cost figures, the 11% and 8% limit results, and the ineligible scope_344 all match the decision metrics. However, the creative recommendation's claims that there is no explicit CTA and that the address is small and hard to read on mobile cite a 'media description' that is not in the evidence refs, so those image details are not tied to a citation.

## case_61: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan recommends keeping the eligibility text ('18+ in most eligible states... Void where prohibited') visible on the football-season image, but no cited evidence or image detail confirms that text is on the shipped creative. The funding decision itself (ad_64 at $140 in scope_1087) is consistent with the metrics and the placement rule.

## case_62: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question with $62 to ad_136 in scope_675 and $63 unallocated, and the cost-per-outcome and failure-rate figures match the decision metrics and cited reports. Ad_135 is correctly excluded because its latest limit is $0 with no remaining capacity, and the choice is consistent with the objective, secondary limit and budget.

## case_63: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The ad_28 $131 block projects 15 outcomes (131/414.16 × 48 = 15.18) versus 9 for the ad_29 $62 block (62/414.16 × 64 = 9.58), and both secondary rates (7.69% and 7.46%) match their cited reports and meet the 10% limit. The one-block constraint and $14 unallocated balance are applied correctly, with the baseline difference explained. The only minor gap is that decision_metrics reports historical outcomes (48, 64) while the decision rests on projected counts.

## case_64: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The question requires counting each eligible organization once at first verified sandbox publish, but the plan's 36 qualifying outcomes and $8.17 cost per outcome for ad_132 never state whether they were deduplicated by organization, so the primary metric's basis is unverified. The funding choice otherwise matches the scope table, creative requirement, and decision metrics.

## case_65: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the placement question: it explains the scheduled-versus-final gap (288 funnel events vs 69 qualifying outcomes), puts the full $135 on the only eligible scope, and its cost-per-outcome and failure-rate figures match the decision metrics. The one gap is that the comparisons field is empty, so the ad_58 vs ad_61 cost difference is not written out as a formal comparison.

## case_67: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The allocation of $155 to ad_124 in eligible scope_349 is consistent with the decision metrics: net value ($3,745.92 vs $2,401.92), cost per outcome ($8.55 vs $11.98) and the 6.32% return rate under the 8% limit all reconcile with the cited reports. The one weak point is that the rationale's breakdown of the 408 excluded orders (unfulfilled and different-SKU) is not in the cited evidence, though it does not change the decision.

## case_68: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The budget allocation, cost figures, return rates and scope_1093 ineligibility are consistent with the metrics. However, the creative recommendation describes ad_92's packshot as white-on-white with only 'AIR' on the heel, and that description has no citation in the evidence refs or the creative reference's source_id (which points only to ad_95). The shop-now CTA is also uncited.

## case_70: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan matches the baseline, its figures check out ($79.45/19 = $4.18, 3/38 = 7.89%), ad_92 clears the 8-outcome minimum and the 10% return limit, and no scope cap applies to it. The one open point is that the 7-day return-rate report is not reconciled with the return window in the success definition, but the cited report is the client's named secondary metric, so this does not change the decision.

## case_71: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan's cited evidence for video-segment_558 gives the played window as 31.7s-33.0s, but the rationale and comparison use 31.7s-35.8s to show the footage meets the running-footage requirement. The creative claims (the 188 CTA clicks, 14,913 starts, and the dog and mountains description) also have no support in the cited evidence details.

## case_72: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale says our own ads sit at about 2.2–2.5% engagement, but the cited delivery_1981 gives ad_85 only 2,191 clicks on 134,162 impressions (about 1.6%) and no interaction count, so the 2.2% lower bound is unsupported. The claim that scope_1098 data is from October and the unsourced claim that the ad_86 image has no offer also lack citations.

## case_73: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers both questions: delivery_1988 is excluded because it sits in ineligible scope_1099 and lacks outcome and failure-rate results, and the $125 goes to ad_135 in eligible scope_1100. The $4.91 and $6.22 costs per outcome, the 10.0% and 9.8% failure rates, and the baseline match all agree with the decision metrics and evidence.

## case_74: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan allocates the full $160 to ad_127, which has 22 confirmed outcomes (above the 11 minimum), a $3.53 cost per outcome that matches its $77.56 spend, and a 7.27% substitution rate within the 10% limit. The rationale, baseline match, and absence of a scope cap or published ad_127 limit are all consistent with the inputs.

## case_75: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale says ad_54's artwork carries the team, project or key ownership breakdown that ad-limit_638 requires, but the plan's own creative note cites only a hedged subhead and spend-by-model cards with no team, project or key rows, and proposes adding the breakdown row only as an 'ideally' change. The funded ad therefore does not yet meet the signed placement requirement, and the rationale overstates the match.

## case_76: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The audited share for ad_23 (97 of 110 over 7 days) is reported for a shorter window than the 192 claims and $1234.08 spend used for cost per claim, and 110 QR sessions cannot contain 192 claims. The plan does not show that the denominator includes all attributed sessions as the question requires, and the 88.18% pass is only one session above the 88% limit.

## case_77: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan's arithmetic matches its decision metrics (for example, $720.12/162 ≈ $4.45 and 48/672 = 7.14%), the $120 allocation respects the scope_167 cap, and ad_158 is funded only where it is eligible. It correctly declines to credit a single creative edit because the test changed both the opening line and the CTA, and it states a follow-up test to isolate them.

## case_78: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The proposed follow-up edits the copy, but ad-limit_927 defines the approved package as the delivered ad with its associated asset, caption, and CTA, and the plan never addresses whether that caption change needs re-approval. The rationale also says the remaining budget stays unallocated, which conflicts with the $125 full allocation and $0 unallocated shown in the plan.

## case_80: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The core numbers and the single-edit conclusion check out, but the plan asserts facts that no scope or cited evidence supports: a 35-44 age band in the claim scope, that ad_108 uses different media and copy, and a comparison to 'peer Square ads'. These unsupported details affect where the result can be claimed and repeated.

## case_81: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale calls about 9.2 and 5.2 "contribution per dollar," but those are gross value per dollar (21×$42/$96.14 and 12×$42/$96.14). Net per dollar from the decision metrics is about 8.17 for ad_123 and 4.24 for ad_124, so the stated gap is overstated, though the ranking and the $155 to ad_123 decision still hold.

## case_82: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan uses the $110 shared cap effective 2026-10-05, and its allocations, cost per outcome, and failure-rate figures all match the cited reports. The only gap is that the claim that neither ad shows a passing result is cited only for ad_136, not ad_135.

## case_83: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale defers the ad_75 follow-up-test decision to after the 2026-04-27 settlement, but the decision_deadline is 2026-04-26, so the plan gives the client no action on the test before the deadline and does not say how to handle that gap. The $77 commitment to ad_76 and the metric arithmetic otherwise check out against the evidence.

## case_85: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question (the edit is not applied yet), and its numbers agree: 476.84/84 = $5.68, 63/665 = 9.47% meets the 10% limit, and ad_174's uninstall result is pending until 2026-10-22, after the deadline. The Colorado $130 allocation respects the scope cap and budget, and the opening-line credit is supported by the single-element test.

## case_86: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The arithmetic and the ad_208 decision check out, but the comparison asserts that both arms shared delivery date 2026-04-24, and that both kept about 55% of playbacks through 3.1s with 15s versus 6s cuts. The cited evidence only dates delivery_1995, and nothing cited supports the playback figures or cut lengths, so the claim that the arms were held fixed is not fully sourced.

## case_87: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale cites 'Dunkin' peer ads' in other scopes with no confirmed uninstall rate for this campaign, but neither the scopes table nor any cited evidence mentions Dunkin' or those ads, so this claim is unsupported even though it does not drive the allocation. The numbers, the pending ad_13 status and the $65 cap are otherwise consistent with the evidence.

## case_88: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The question asks for the test cost with settlement included, but the $50 estimate covers only the arm floors and setup, and the plan never states whether settlement is zero or unknown. The plan also marks the test as fitting the deadline without reconciling the January 31 result date with the January 30 decision_deadline.

## case_89: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the timing question, and its numbers match the report: 54/618 = 8.74%, $686.16/84 = $8.17, and $686.16/138 = $4.97. It correctly excludes ad_153 while its return rate is pending, funds only the eligible Mumbai scope within the $150 cap, and credits the outcome lift to the opening line because only that line varied.

## case_90: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan calls the 38 and 22 qualifying outcomes 'confirmed net fulfilled featured Apple units,' but no cited evidence shows that canceled or returned units were deducted or that the count is units rather than orders. The cost-per-unit ranking depends on that count basis, and the arithmetic and limit checks are otherwise consistent.

## case_91: pass

- evidence: 4/4 checks pass
- reasoning: 4/4 checks pass
- decision: 5/5 checks pass
- judge: pass: The allocations respect the $101 and $64 caps and the signed $83 ad limit, and the $27 remainder correctly fails the $48 two-arm minimum, so the Eastern test is rejected on budget and on timing. The decision metrics match the rationale on which ads meet the 12% limit. The plan does add unsourced held-fixed details, such as the 18+ audience and the CTA text, but they do not change the decision.

## case_93: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan never reports the requested count of one verified trade-in estimate for an eligible model and condition. It also proposes an overlay that changes the approved asset, which the signed handoff (ad-limit_903) restricts to the delivered ad and its associated asset, so the follow-up test depends on a sign-off the plan has not obtained.

## case_94: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question, and its cost-per-outcome figures, invalid-code rates, and ineligible-scope costs all match the decision metrics and outcome reports. The only issue is a minor unsupported descriptor: the rationale calls scope_692 'desktop web', but the scope table says only 'web'. The ad-versus-region confound is disclosed, so the decision stands.

## case_99: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers both questions: delivery_2004 is rejected as a benchmark because it is in an ineligible scope and has no fulfilled-order or cancellation data, and the full $145 goes to ad_67 in scope_1111. The cited figures reconcile (1406.72/252 = $5.58, 28/630 = 4.44%, and the 8% limit is met). One minor gap is that the plan never explicitly ties the 'qualifying_outcomes' count to fulfilled_featured_multipack_order, though the outcome reports are the only success-event source.

## case_100: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The proposed comparison never assigns its arms to a specific scope or ad, so the switch rule ('lower cost than the current arm') compares against an undefined baseline. The plan also skips whether the test can read out before the 2026-05-09 decision deadline, even though the request gave that deadline explicitly.

## case_101: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers both parts of the question: ad_102 is the placement image, and the amber tea-swirl ingredient inset carries over. The figures reconcile (161 outcomes on $709.17 is $4.40, and 21 of 357 is 5.88%), the $135 budget and the 8% limit are respected, and the scope_1114 exclusion matches its ineligible flag. The inset is kept because the sign-off permits it, not because a test credited it with performance.

## case_102: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The decision is sound: ad_13 has 22 confirmed outcomes, a $3.36 cost per outcome, and a 7.38% uninstall rate that meets the limit, and the metrics check out against the cited reports. However, the rationale's claim that ad_12 has a $65 ceiling appears in neither the case scopes table nor the cited evidence, so it is unsupported, though it does not change the allocation.

## case_103: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The sign-off check for ad_55 rests on artwork and CTA claims with no cited source: the evidence refs describe ad_54's Learn More CTA and copy, but nothing cites ad_55's 'Request a demo' CTA, its subheadline, or the Cursor provider card and price tile. The arithmetic and the ad_54 rejection are consistent with the metrics.

## case_106: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The creative recommendation says the ad_122 earbud is blurred and the shot has no offer, but the cited detail only says a hand holds the clip-on earbud toward the camera, so these claims lack support. The plan also reports 195 retained orders as confirmed without reconciling them with the 29-of-348 return report, which implies a different order base.

## case_107: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan books the full $160 on ad_156 and says the caption gain is carried forward, but delivery_574 cost $8.74 per order versus ad_41's $7.28, so the plan's own proposed keep rule (lower cost in each treatment delivery) fails on current evidence. The caption gain is credited on the pooled result alone, which overstates what the audited data supports. Minor: the 25-34 age band in held_fixed is not in the scopes table or cited evidence.

## case_109: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan commits $67 to ad_61 in eligible scope_366, which matches its confirmed metrics (44 outcomes at $7.33, 10.11% failure rate), the $67 ad limit, and the $135 budget. It treats the ad_58 revised-copy test as an unfunded hypothesis and states that test cost and deadline fit are not estimated.

## case_111: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question by putting the full $130 on ad_140 in eligible scope_370. Its decision metrics match the rationale and evidence: $5.50 cost per outcome (440.05/80) and a 10.0% failure rate (42/420) that meets the 12% limit, while ad_139 fails at 13.0% (39/300). The baseline matches the plan, and the budget and scope cap are respected.

## case_112: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The finding limits the claim to 'age 25-34', but no age targeting appears in the scopes table, the held-fixed list, or any cited evidence, so the stated audience scope is unsupported. The rest of the arithmetic (cost per order, failure rates, the $2.78 Pune figure) checks out, and the allocation respects the $120 cap and the 10% limit.

## case_113: pass

- evidence: 4/4 checks pass
- reasoning: 4/4 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan's allocations, failure-rate pass/fail calls, cost-per-outcome figures, and the $48 test-cost and 2026-04-10 deadline analysis all match the decision metrics and cited evidence, and it correctly declines to fund the test because results would land after the review date. The only minor issue is the ambiguous 'no media (text-only)' held-fixed line alongside the $24-per-arm media requirement, which does not change the decision.

## case_114: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The allocation of $160 to ad_81 matches the baseline and the decision metrics: 21 confirmed outcomes at $5.43 (114.08/21), substitution 7.89% (6/76) within the 10% limit, and ad_82 at $9.51 with 12 outcomes. The plan answers the commit question, and the rationale's claims that ad_82 is capped at $80 and that no pending reports exist are supported by the cited evidence. The one gap is that the outcome reports are labeled 'qualifying outcomes' without showing the one-per-customer and fulfilled criteria from the request, but this does not change the decision.

## case_115: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan's primary metric is "qualifying_outcomes," but the question requires net fulfilled featured Apple units with cancellations and returns deducted, and no cited evidence shows that deduction. The rationale still presents the $6.26 and $10.02 figures as cost per net fulfilled featured unit, so the ad_09 choice rests on an unverified metric match.

## case_116: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question, and its cost-per-outcome figures ($6.52, $9.78, and the ineligible $5.82) match the cited spend and outcome counts. It correctly excludes scope_375 and fits the full $150 into scope_373, with the 10.0% invalid-code rate passing the <=10% limit. The main caveat is that the funded ad has zero headroom on that limit and the only dated delivery record is from 2026-04-02, which the rationale does not address against the 2026-05-23 cutoff.

## case_117: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The allocation of $135 to ad_21 in scope_706 matches the cost-per-claim, rejected-rate, and cap figures in the metrics and scopes, and the device/OS breakdown is correctly identified as the deciding factor. The only loose end is an uncited reference to 'Lindt peer ads,' which appears in no input and does not affect the decision.

## case_118: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question: only $77 of the $155 can be committed because ad-limit_81 caps ad_38, and ad_37 is excluded because its primary outcome is pending past the decision deadline. The rationale, decision metrics, and cited reports agree on outcome counts, rates, and the secondary limit.

## case_119: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The $65 allocation to ad_55, the zero settled count for ad_54, and the proposed test all match the metrics and account note. However, the claim that ad_55 uses a 'Request a demo' CTA and demo-focused copy is not tied to any cited copy line or image detail in evidence_refs, so the creative contrast is unsupported.

## case_121: review

- evidence: 4/4 checks pass
- reasoning: 4/4 checks pass
- decision: 5/5 checks pass
- judge: concern: The proposed California test needs $54 of media in scope_319, but only $39 remains under the $91 cap after the $52 rollout, so the comparison as specified breaches the cap while being marked fits_budget: true. The plan defers this to a separate slot or cap approval without a feasible option, and it also doesn't say what to do by the 2026-09-26 deadline, which the test cannot meet.

## case_122: pass

- evidence: 4/4 checks pass
- reasoning: 4/4 checks pass
- decision: 5/5 checks pass
- judge: pass: The arithmetic reconciles (for example, 106/21 = 5.05 and 6/56 = 10.71%), the LA ad_101 exclusion follows from its 10.71% cancellation rate against the 8% limit, the $68 and $71 allocations respect the signed limit and scope caps, and the $37 remainder correctly fails the $54 two-arm minimum, so the test is rejected for budget and timing. A minor gap is that the comparison does not map its arms to specific ad_variant_ids.

## case_123: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the claim and repeat-venue questions, and its numbers match the decision metrics (ad_176 at $3.74 per order and 7.5% cancellation, ad_102 at $7.77 and 6.6%). It correctly limits credit to the combined opening-line and CTA change and keeps Orange County out because scope_218 is ineligible, and the $135 allocation respects the budget and scope cap.

## case_124: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The creative diagnosis is not backed by the cited evidence: the claim that the video shows no publish step has no timestamp, and the proposed copy is modeled on ad_114's copy without citing any ad_114 copy line. The plan also reads the 648 in secondary-report_962 as projects produced, although 48 of 648 is the failure-rate denominator, which may mean those projects were already published and checked.

## case_126: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The proposed follow-up headline 'Turn this group chat into a working app' introduces build framing at 00:00-00:01, while the signed handoff requires the group-chat problem to be visible before any build workflow is introduced, so the test may breach the handoff. The follow-up test also has no budget, since the full $145 is allocated to ad_199.

## case_127: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan marks both arms' cost-per-outcome and failure-rate results as confirmed with nothing pending, but the cited secondary report covers only 3 days while the request's credit rule is a seven-day window after the ad click, and the plan never shows the outcome counts use that window. That leaves the reconciliation the request asked for unverified, and the ad_196 reserve decision depends on it.

## case_128: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The decision to keep the full $125 on ad_09 is sound: ad_145's secondary result is pending past the 12-22 deadline, so it cannot be funded under the 6% limit. However, the comparison cites a pending denominator of 784 for ad_145 that does not appear in the cited evidence (secondary-report_622 says only 'pending, expected 2026-12-23'), so that figure is unsupported.

## case_129: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The funding decision ($70 to ad_25, with ad_24 held as pending) matches the outcome, secondary, and cap evidence, but ad_24's decision metric reports $108.27 spend with no citation, duplicating ad_25's cited figure. That number should be sourced or corrected, though it does not change today's allocation.

## case_131: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale's engagement target figures (ad_09 about 3.7% and ad_11 about 4.4% interactions per impression) and the ad_09 image description (performance claim, tiny low-contrast fine print, no offer) have no cited evidence, and cited delivery_2021 gives only 1,870 clicks on 63,340 impressions with no interaction count. The plan also treats qualifying_outcomes as net fulfilled units without evidence that cancellations and returns were deducted.

## case_132: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan's primary metric is 170 raw qualifying outcomes, but the request's success event is net fulfilled featured Apple units with canceled or returned units deducted, and the plan never shows that deduction or confirms the outcomes are Apple units. The ad_11 claim that it shows AirPods Max 2 also has no cited image detail.

## case_133: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale says the scope_1131 result comes from an 'earlier December window,' but no cited evidence gives dates for outcome-report_4265 or secondary-report_2091, so that claim is unsupported. The plan also never confirms that the 60 and 48 qualifying outcomes are attended demos counted once per company, as the request specified.

## case_134: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The primary metrics are cited to a single delivery day (2026-11-25, $506.16), but the secondary rejection rates (48/660 and 42/642) are cited as covering 3 days, so the 8% limit is not checked on the same window as the cost comparison. The plan should confirm the windows match or flag the mismatch, since ad_148's 6.54% has only 1.46 points of margin.

## case_135: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The allocation, arithmetic, limit checks and scope_385 exclusion all match the metrics and evidence, but the rationale says the 'signed review for ad_58' excludes certain workspaces, and no cited evidence supports that measurement claim, so it should be removed or sourced before it goes to the client.

## case_138: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The London test runs in scope_295, which already carries the $58 ad_21 rollout, but the plan only checks the $181 total budget. Adding the two $23 test arms brings London spend to $104, above the $76 scope_295 cap and the $58 ad_21 maximum in ad-limit_22. The plan's fits_budget and fits_deadline checks don't catch this.

## case_139: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The $80 allocation to ad_42 matches its confirmed 11 outcomes ($6.62 each), its 7.41% return rate under the 10% limit, and the $80 ad-limit cap, and ad_41 is correctly held because its primary result is pending past the deadline. One minor gap: the rationale calls peer ad_44 ineligible, but ad_44 appears in no cited evidence or scope, though this does not change the allocation.

## case_140: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The decision metrics use generic "qualifying_outcomes" and never show that they equal verified first published working projects, with URL and workflow checked and one count per builder. The $4.52 cost per outcome therefore may not measure the requested success event, and the "roughly 32 projected outcomes" inherits that gap.

## case_141: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The $135 allocation to ad_101 in scope_387 follows from the decision metrics: ad_102 is cheaper at $4.28 but fails the 8% cancellation cap at 9.0%, while ad_101 passes at 6.0% with $5.62 per outcome, and the plan correctly gives nothing to the ineligible scope_388. The recalculated rates and costs match the cited figures.

## case_142: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question: delivery_2039 is correctly rejected as a benchmark (outbound clicks only, ineligible scope), and the full $160 goes to ad_127 in the only eligible scope. The cited figures ($4.74 vs $5.79, 8.11% and 7.81% substitution) match the decision metrics and the $160 cap. The rationale's 2026-03-31 delivery date for scope_1137 does not appear in the cited evidence, but it does not affect the decision.

## case_143: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The primary and secondary metrics rest on delivery records dated 2025-09-28, months before the 2026-02-04 cutoff, and both ads show identical spend of $516.95, yet the plan labels them 'confirmed' without stating the outcome window. The $82/$63 split depends on these figures being current.

## case_145: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale's projected net values ($343 for ad_92, $259 for ad_93) follow the requested per-reservation method, but the decision_metrics report net_value of $4,707.13 and $3,721.13 for the same ads. Those figures use full historical spend and omit the $2 incentive, so the two sets of net_value numbers disagree even though both rank ad_92 first.

## case_147: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question by allocating the full $130 to ad_55 in eligible scope_391, the only ad that meets the 20% no-show cap there. The cited figures match the decision metrics ($4.05 vs $5.49 cost per outcome, 21% vs 18% no-show rate), and scope_392 is correctly excluded as ineligible. The plan is consistent with the objective, secondary limit, and budget.

## case_148: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: Both ads show identical spend of $496.85, and ad_47's figure matches a single-day delivery record from 2025-12-08, so the cost-per-outcome values may not reflect the window ending at the 2026-08-20 cutoff. The claim that ad_46's capacity 'cannot be transferred' also does not appear in its cited limit detail.

## case_149: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The $120 allocation to ad_131 follows from the metrics: $5.82 cost per outcome on 19 outcomes, a 7.28% failure rate under the 10% limit, and 19 outcomes above the 8-outcome minimum. The per-ad arithmetic checks out, and ad_132's $60 cap and higher cost support excluding it.

## case_150: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The allocation (ad_50 with $62 in scope_723, ad_51 with $35 in scope_724, $28 unallocated) is correct and matches the baseline, and the limit checks pass. However, the rationale calls $3.20 'contribution per dollar' when it is cost per outcome (spend/outcomes); net value per dollar for ad_50 is about $7.12, so the stated figure doesn't match the decision metrics even though the conclusion holds.

## case_151: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The decision is right and the other figures reconcile, but the rationale says ad_124 yields about $5.97 of contribution per dollar, while its net_value of $2,692.76 on $541.24 spend is about $4.97 per dollar ($5.97 is the gross return ratio). The plan also labels ad_124 as a 'QuietComfort video' without citing evidence for that creative detail.

## case_152: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The $150 goes to the only eligible scope, the cost-per-outcome and return-rate figures reconcile with the cited reports, and the rejection of the past result rests on ineligibility. The one weak point is the rationale's claim that the scope_1140 delivery ran in April, which no cited evidence dates.

## case_153: review

- evidence: 4/4 checks pass
- reasoning: 4/4 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale's claim that past attendance reports arrived about 5 days after delivery is not in the cited evidence; secondary-report_852 and _854 only give a 5-day observation window ("over 5 days"), so the timing argument against the 2026-01-17 review date is unsupported. The plan also does not address the one-attended-demo-per-qualifying-company counting rule.

## case_155: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The allocation of $155 to ad_123 in scope_398 follows from the metrics: 160 outcomes at $42 gives net_value of $5,863.12, which beats ad_124's $3,847.12, and both pass the 8% return limit. The rationale discloses that about 300 of the 328-order gap is unexplained rather than hiding it.

## case_156: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The primary metric uses 'qualifying outcomes' with 'confirmed' status, but nothing in the cited evidence shows those counts are net fulfilled featured Apple units with cancels and returns deducted, which is the stated success event. The ad-level figures and the late-rate limit checks are otherwise consistent with the rationale and the cited reports.

## case_157: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale says ad_98 passes the visual requirement because its image shows a phone in hand, but the creative recommendation says the screen is unreadable and the visual requirement is only partly met. The plan still funds the unchanged ad_98 with the full $130 without stating that placement approval would fail as shipped.

## case_158: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The ranking is correct: ad_123 yields about 4.86 contribution per dollar versus about 4.42 for ad_124, and the rationale's cost-per-outcome figures, net values and return rates all match the decision metrics. Both ads meet the 8% limit, and the full $155 is allocated to the scope cap. One caveat is that both ads show an identical $996.93 spend and ad_124's spend has no delivery record, but the ranking would only flip if ad_124's cost per outcome fell about 9%.

## case_160: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The decision metrics and cost math check out, but the creative claims are not tied to any cited evidence: the ad_21 end-card timing (00:05-00:06), the 'Send a free gift secretly' sign at 00:01-00:05, the Lindt 'busy ribbon' legibility note, and the 'Shop Now' CTA appear in no cited evidence detail or scope row.

## case_161: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan says delivery dates were held fixed, but ad_92 ran in one delivery (647) while ad_173 pooled two (648 and 649) with no dates given, so the claim that the size sentence was isolated, and the 74% and return-rate attributions, could be confounded by timing. The arithmetic and the keep-ad_92 decision are otherwise consistent with the metrics and the 10% limit.

## case_162: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan says ad_75's caption names the exact electric trim, but the quoted copy ('Could the Kangoo E-Tech electric work for your next route?') names only the model, and the featured trim is never identified. The caption quote is also not in any cited evidence detail, so the signed-limit compliance is asserted rather than shown. The budget, metric and no-show arithmetic checks out.

## case_164: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The decision_metrics_json labels ad_01's primary result (27 outcomes, $4.14) as "confirmed," but the rationale and evidence describe that figure as an operational rolling export with pending checks and no confirmed result at the cutoff. The decision basis is right, but the metrics record contradicts it on which counts are confirmed.

## case_165: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The allocation arithmetic and rationale match the metrics, but the decision metrics use 'qualifying_outcomes' from an August one-day delivery without showing they equal first_submitted_review_of_passing_agent_change. The comparison also holds 'desktop' fixed, which the scope table does not support (it lists macOS), and says 'same region' while the two live scopes are in different regions.

## case_166: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The arithmetic and funding decision check out, but the comparison finding limits the claim to a '35-44' age segment, and that detail appears in neither the scopes table nor the cited evidence, so the claim's scope is partly unsupported.

## case_168: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The allocation and cost figures reconcile with the reports, but the creative recommendation credits ad_29's 'checking which unlocked phones work' copy line and its 'Learn More' CTA without any cited copy line, image detail or timestamp in evidence_refs.

## case_169: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The allocation of $120 to ad_47 in scope_733 is the lowest-cost eligible option. The rationale's figures ($3.68 cost per outcome, 6.29% failed delivery, $5.03 for scope_734) match the decision metrics and the cited reports, and the breakdown explanation answers the question. The plan does not explicitly confirm that the outcome counts apply the first-confirmed-delivery-after-click credit rule, but nothing in the cited evidence contradicts it.

## case_170: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers each question: it declines the Square engagement target because delivery_2057 measures a different outcome, allocates the $140 cap to ad_107 in eligible scope_1149, and cites a specific peer headline for the creative idea. The cost figures ($4.75 and $6.11), the 0/175 misrouting rate, and the exclusion of ineligible scope_1150 all match the decision metrics and evidence.

## case_171: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan funds ad_68 as it currently exists, but its own creative findings say the video never names the multipack or shows availability before the montage, so the funded creative may fail the placement requirement. The rationale also says to add the availability-first change now, while the comparison rule keeps montage-first unless a test favors availability-first, so the shipped version is unclear.

## case_172: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The ad_75 image recommendation credits ad_76's 44 outcomes to its 'E-Tech Electric name in a street scene', but the comparison varies image, CTA and copy together, so no test isolates the image. That street-scene description also has no cited image detail or evidence reference.

## case_173: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The $145 goes to ad_68 in scope_736, the only eligible scope, and the decision metrics, rate calculations and cancellation rates (5.38% and 5.56%, both within the 8% limit) match the cited reports. The scope-over-ad breakdown is explained, and the baseline agrees with the plan.

## case_175: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale says ad_140 posts $3.92-$4.79 in the ineligible scopes, but the cited reports give ad_140 $6.16 in scope_741 (604.10/98) and $4.79 in scope_743; the $3.92 figure is ad_139's scope_741 cost (604.10/154). The allocation still holds because the scope_742 metrics are correct and the ineligible scopes get nothing, but the rationale misstates the comparison.

## case_176: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers each part of the question, and its figures check out: $1205.36/195 = $6.18, $1205.36/143 = $8.43, 39/507 = 7.69% and 55/693 = 7.94% all match the cited reports. It funds the eligible scope_1154 up to the $160 cap, rejects the Pixel extract as an engagement target with stated reasons, and cites the peer detail behind its creative idea.

## case_177: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the commit question, its net values, per-outcome costs, late-delivery rates and the 11-outcome minimum all match the decision metrics, the $125 budget and scope cap are respected, and it matches the baseline. The only caveat is that the figures are historical results from the 2026-12-05 delivery, so projecting them onto the new $125 is an assumption the rationale does not flag.

## case_178: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan's arithmetic matches its cited reports (e.g., $320.44/68 ≈ $4.71; 12/252 ≈ 4.76%), the ad-by-scope ranking is stated correctly, the $0-capped and ineligible scopes are excluded, and the $120 allocation respects the scope cap and the 8% limit. The plan does not explicitly restate the first-confirmed-delivery crediting rule, but nothing in the plan contradicts it.

## case_179: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan never shows that canceled or returned units were deducted from the 198 and 153 counts, which the question requires. Both ads also report identical spend of $870.39, yet only ad_09 has a matching delivery record, so the ad_11 spend figure is unverified.

## case_180: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The allocation respects the $125 scope cap and the 8% late-delivery limit. The net values, cost per outcome, and contribution-per-dollar figures in the rationale all reconcile with the decision metrics, and ad_50 is correctly chosen as the higher-contribution eligible creative. The plan does not show that the qualifying-outcome counts follow the paid, fulfilled, retained-through-return-window definition, but this does not change the decision.

## case_182: review

- evidence: 4/4 checks pass
- reasoning: 4/4 checks pass
- decision: 5/5 checks pass
- judge: concern: The deadline conclusion rests on a reporting lag the cited evidence doesn't show: the secondary reports say "over 5 days", which describes an observation window, not a settlement delay after delivery. The plan also gives 2026-01-19 as the report date, but 5 days after the 2026-01-13 cutoff is 2026-01-18.

## case_183: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The allocation respects the $125 budget and the scope_749 cap, and the net values, cost-per-outcome figures, and 8% late-delivery checks all reconcile with the cited reports. The only nit is that the rationale's "$26 / $4.59 ≈ 5.7" is a gross value-to-cost ratio, not the net contribution per dollar (about 4.66), but the ranking is unchanged.

## case_184: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan treats the 72 and 156 qualifying outcomes as the question's "one attended featured-trim test drive per eligible business" count, but no cited evidence shows that deduplication or trim filter was applied. It also relies on a July 2025 test without noting it is about nine months old relative to the April 2026 cutoff, and cites "Ford peer ads" that appear nowhere in the evidence.

## case_188: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The outcome reports for ad_33 and ad_34 show identical spend ($539.52) and identical qualifying outcomes (128), yet the plan treats both as confirmed without flagging possible duplicate reporting. The rationale also says ad_33 includes the multi-colorway set, which no cited evidence states, and the 7-day secondary window is not shown to match the 'after returns close' rule in the question.

## case_189: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The 83.33% audit share (50 of 60 starts) is inconsistent with the 84 verified outcomes the plan uses for cost, since audited starts should include every start that never reached verification and so should be at least as many as verified completions. The plan also takes the share from a 7-day report while the cost uses the full delivery, so the 82% pass for ad_139 is not verified against the latest published snapshot.

## case_190: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The $4.33 and $5.48 costs and the 4.35% and 5.56% cancellation rates match the cited counts, but the outcome reports only say 'qualifying outcomes'. The plan treats them as fulfilled, paid, featured-tiramisu, de-duplicated orders without citing that, and the $135 recommendation depends on that match.

## case_191: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The $75 allocation to ad_118 is supported by its latest ad limit, and the decision metrics match the cited outcome and secondary reports ($971.3/231 ≈ $4.20, $971.3/165 ≈ $5.89, 64/864 ≈ 7.41%, 21/441 ≈ 4.76%). The plan answers the question, is consistent with the $150 budget and the ≤10% return limit, and explains why ad_117 gets nothing despite its cheaper cost. The mention of Anker peer ads is unsourced but does not affect the decision.

## case_192: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan funds ad_201 at $150 today, but its own evidence says the played footage never shows the product (product_visible false) and the signed handoff ad-limit_826 requires a visible side-on clip view in this placement. The plan doesn't reconcile this with the go-live decision. It also calls segment 562 the highest of three segments without citing a click count for segment 563.

## case_193: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan never shows that the qualifying outcomes for ad_102 and ad_101 are paid, fulfilled featured tiramisu drink orders. The scope is an oolong/matcha audience, and the reports only say 'fulfilled orders', so the $3.92 cost per outcome may not measure the requested success event. The creative claim that ad_102 uses small, hard-to-read script and a Da Hong Pao cup photo also has no cited source for ad_102 itself.

## case_195: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The allocations ($60 and $90) match the signed ad limits, the cost-per-outcome and substitution figures recompute correctly from the cited reports, and ad_129 is correctly excluded for failing the 10% limit. The proposed opening-shot test isolates one variable, cites the 00:00-00:02 timestamp, does not claim credit for any element, and is explicitly kept out of today's spend.

## case_196: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan's arithmetic and eligibility handling check out, but it never confirms the requested rule of counting one paid, fulfilled order per eligible customer; the 132-vs-78 outcome counts come from a single 2026-06-19 delivery while the substitution data covers a 3-day window, and the plan calls the results final without any significance check.

## case_197: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan funds one signed $142 ad_76 block in eligible scope_417, which projects 32 outcomes (142/432.6 × 100, rounded down) against 20 for the $69 ad_75 block. Its 15.31% no-show rate meets the 18% limit, the $142 fits the $155 budget, and the rationale correctly explains the departure from the baseline.

## case_198: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale says delivery_2082 carries $1,185.90 of spend, but the cited evidence for that extract lists only funnel events and no spend figure, so the number is unsupported. The allocation decision itself is consistent with the decision metrics: $3.99 and $4.92 per outcome recompute correctly, both substitution rates meet the 10% limit, and the $160 fits the scope cap.

## case_199: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The allocation to ad_51 in scope_419 is correct, but the rationale's 'net value per dollar' of about 5.7 vs 4.6 does not match the decision metrics: 5.7 and 4.6 are gross value per dollar ($26 × outcomes ÷ spend). The net_value figures (4290.5 and 3250.5 on $909.5) give about 4.7 vs 3.6.

## case_200: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question (no Atlanta edit before the deadline, control ad_81 gets the $160 scope cap), and its figures check out: $790.32/78 = $10.13, $790.32/132 = $5.99, and 60/678 = 8.85%. It correctly holds ad_170 as pending because its substitution rate settles after the 2026-07-08 deadline, and it credits the caption line only because the A/B test isolated it.

## case_201: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The allocations ($80 to ad_41 in scope_760, $35 to ad_42 in scope_761) respect the scope caps and the ad_41 limit, the cost-per-outcome and return-rate figures recompute correctly from the cited counts and spend, and the rationale correctly reattributes the deck's 224 outcomes to ad_41. The plan does not explicitly confirm that the qualifying outcomes are deduplicated to one order per household, but the outcomes are marked confirmed and the decision is consistent with the metrics.

## case_202: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question with the right counting rule: 105 net fulfilled units for ad_09 and 75 for ad_11, both confirmed, with cost per unit ($5.62 and $7.87) and late-fulfillment rates (3.85% and 4.17%, both under 6%) matching the cited figures. It allocates the full $125 to the only eligible scope within its cap and notes the pending outcome-report_1955 as unused.

## case_205: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The $85/$55 split is within the signed limits, excludes ad_164 for its 9.57% rejection rate, and the cost and rejection figures match the cited outcome and secondary reports. The proposed copy-only comparison addresses the question and correctly leaves today's spend unchanged until it is approved and has results.

## case_207: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The allocation rests on performance evidence dated 2026-01-22, about seven months before the 2026-08-25 cutoff, but the rationale calls the results current and confirmed without noting the date gap. The claim that ad_131 and ad_132 differ in image, copy and CTA also has no cited creative detail.

## case_208: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The entire recommendation rests on a single delivery date (2025-10-04), about five months before the 2026-03-14 cutoff, yet the rationale treats this as settled rather than flagging it as a staleness risk for a decision due 2026-03-18. The claim of 'closed seven-day windows' is also not supported by the cited evidence, which mentions only a delivery date and 3-day secondary reports.

## case_209: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale calls the 114 qualifying outcomes "confirmed attended qualified demos," but the cited source only says "qualifying outcomes," and the plan never shows the required one-attended-demo-per-eligible-company count. The allocation still holds because ad_54 fails the 80% audited-share limit and ad_55 is the only eligible passing ad, but the primary cost-per-outcome figure rests on an unverified basis.

## case_210: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale says ad_135 could be revisited once the signed report settles on 2026-10-10, but the decision_deadline is 2026-10-09, so that revisit path falls after the deadline and the plan does not address this. The $62 allocation to ad_136 is otherwise consistent with its confirmed metrics (55 outcomes, $12.69 each, 10.47% failure rate), the budget and the ad limit.

## case_211: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: All four decision-metric rows report the same $1570.38 spend, and that figure matches a single-day delivery record (delivery_1493). The scope_771 outcome reports show different spends ($4187.54 and $2966.18), so the spend used for cost per outcome may be a single-day amount rather than the full period, which could change the ranking. The rationale also calls $6.03 'contribution per dollar', but that is gross value per dollar; net contribution per dollar is about $5.03.

## case_212: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the funding question, and its per-outcome costs, net values and return rates match the cited outcome and secondary reports. Both allocations stay within the scope caps and the $155 budget, and the 8% return limit is met in both funded cells.

## case_213: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question by allocating the full $135 to ad_58 in the only eligible scope (scope_774), and its figures check out: $209.01/57 = $3.67, $209.01/33 = $6.33, and 30/309 = 9.71% is within the 12% limit. The rationale correctly explains that the scope breakdown matters because the ranking flips in the ineligible scopes, which are excluded.

## case_214: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The decision rests on $956.3 spend for ad_86 in scope_778, yet that same figure appears for both ads in scope_778 and for ad_85 and ad_86 in scope_777, and the only dated delivery record is from April 2026, months before the 2026-11-20 cutoff. The plan marks the $4.16 cost as confirmed without stating the reporting window or checking that the spend values are distinct and current. The rationale also cites 'peer Meesho records' that appear in neither the scopes table nor the cited evidence.

## case_215: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question by putting the full $160 into ad_82 in scope_781, the only eligible scope with its cap. The figures check out ($479.75/115 = $4.17; 20/265 = 7.55% within the 10% limit), the allocation matches the baseline, and the decision respects the objective, secondary limit and budget.

## case_216: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The allocation, decision metrics, and arm comparison agree: $8.34 vs $11.24 per order, 93 vs 69 retained orders, both return rates under 10%, and the 0-1667 ms intro versus ad_194's 7800 ms start. The plan correctly limits credit to the bundled 0-5.2 s window and proposes one copy-only follow-up. The only soft spot is the uncited visual description 'people chatting' in the served window.

## case_217: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers both parts of the question: the delivery_2089 benchmark is rejected because it ran in ineligible scope_1171 and has no verified-publish count, and the $120 goes to ad_131 in eligible scope_1172. The cost-per-outcome figures ($7.18 vs $9.23) and failure rates (8.33% and 7.69%, both within the 10% limit) recompute from the cited spend, outcome, and failure counts. The one gap is that the plan never states that outcomes are counted once per eligible organization, as the request specifies.

## case_218: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question by allocating the full $160 to ad_81 in eligible scope_429, and its cost per outcome ($5.08 vs $7.20), substitution rates (10.0% vs 8.0%), and the $4.70 scope_430 figure all match the cited counts and spend. The 10.0% substitution rate sits exactly at the <= 10% limit, which the plan handles correctly as a pass, and the allocation respects the budget and the scope cap.

## case_219: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question: it keeps ad_13, declines to credit the caption lift because the test was contaminated by audience-expansion refills and an ineligible scope, and specifies a clean roster-based retest. The reported figures match the metrics (for example, $880.16/104 = $8.46, 88/1008 = 8.73%, and $528.08/48 = $11.00), and the $130 allocation respects the budget, scope cap, and uninstall limit.

## case_221: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The $40 and $75 split respects the $115 cap effective 2026-11-10, the per-ad limits ($75 and $55), and the 12% failure limit, and the baseline's $130 total is correctly overridden. One minor wording issue: the final sentence attributes the $15 leftover to ad performance and scope eligibility, when it is caused by the shared cap.

## case_222: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question by declining to apply the Northeast creative edit before the flight, since ad_159's late-delivery rate settles on 2026-12-23, after the 2026-12-22 deadline. The figures check out: $742.62/84 = $8.84, $742.62/138 = $5.38, 18/252 = 7.14% (within the 8% limit), and the net values match 84 and 138 outcomes at $26 less spend. The $125 budget is fully allocated to the only eligible, funded option (ad_50 in scope_171).

## case_224: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The allocation and metrics check out: $45 and $75 match the signed limits, the cost and uninstall figures recompute from the cited spend and counts, and ad_99 is correctly excluded. The rationale's claim that the existing ads differ in image and copy has no cited image detail or copy line, so that creative claim is unsupported.

## case_225: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The $75 allocation to ad_71 is supported: 10 confirmed outcomes at $6.79 each clear the 8-outcome minimum, its 7.96% invalid-code rate meets the 10% limit, and the ad-limit_91 ceiling explains why the other $75 stays unallocated. ad_72 is correctly withheld because its outcome count is pending until after the 2026-05-21 decision deadline.

## case_226: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan funds ad_76 in eligible scope_433, the only creative that meets the 18% no-show limit there, and its $5.71 cost per outcome matches the $485.05 spend over 85 outcomes. The rationale's figures agree with the decision metrics and secondary reports, and the allocation stays within the $155 cap and budget. Minor gaps: the rationale mentions Ford peer ads that are not in the cited evidence, and the plan does not address the featured-trim counting rule.

## case_227: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan's arithmetic checks out (12 outcomes × $42 − $94.21 = $409.79; 6/103 = 5.83%; 6/108 = 5.56%). It funds only the confirmed option ad_124 at the $77 ad limit, explains why $78 stays unallocated, and correctly treats ad_123 as pending past the 2026-06-20 deadline.

## case_228: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The creative recommendation cites '90 CTA clicks on 10,725 playbacks' for ad_198's final segment, but no cited evidence (video-segment_551 or the evidence_refs) contains those figures, so this unsupported number is presented as support. The on-screen schedule details and copy line are also not in the cited evidence refs.

## case_229: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The creative recommendation says Lindt's cream-gold headline 'loses legibility over the busy ribbon,' but no cited evidence or image detail for ad_20 supports that visual claim, which is only tied to the headline and CTA copy. The rationale also says Cadbury's 7-day report measures free-gift claims, when the cited evidence describes it as an outbound-click report.

## case_231: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The allocation to ad_25 is correct: it is the only ad that meets the 8% failed-delivery limit in the one eligible scope, and the cited figures recompute correctly. However, the rationale labels ad_25 as the "FinServ guide," a creative claim that appears in neither the scopes table nor the cited evidence, and creative_recommendations is empty.

## case_232: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The numbers, the $67 cap, the exclusion of the ineligible scope_441, and the decision to withhold the ad_102 test all check out. However, the plan says to revisit after the cohort settles on 2026-07-25, which is one day after the 2026-07-24 decision deadline, and it does not say what happens to the test if the deadline passes first.

## case_233: pass

- evidence: 4/4 checks pass
- reasoning: 4/4 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question, and its numbers reconcile with the cited reports: $93/26 = $3.58, $93/33 = $2.82, $93/21 = $4.43, and the transfer-failure rates match 4/53, 8/61 and 4/51. The $44 remainder is below the $64 needed for two $32 arms, and the seven-day window makes the 2026-03-15 deadline impossible, so the test is correctly deferred.

## case_234: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: Four different ad-scope cells all report the same $1207.7 spend, and the ad_114 delivery record is dated 2025-11-26, yet every cost-per-outcome figure is marked confirmed without checking for duplicated spend. The plan also treats the raw qualifying outcomes as one verified first-published project per builder without evidence of per-builder deduplication.

## case_235: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The allocation, limits, budget, and arithmetic all check out, but the rationale schedules the ad_54 settlement review for 2026-01-18, one day after the 2026-01-17 decision deadline, without saying what to do if the deadline arrives first.

## case_236: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan books ad_13 at its $105 cap, which is the only version with a verified in-video pickup-time choice, and the cost-per-outcome ($6.41), uninstall rates (7.84% and 6.52%) and segment figures all reconcile with the cited reports. The phone-first opening is only proposed as a later test, so the plan does not claim an unproven creative effect.

## case_237: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan allocates the full $135 to ad_23 and calls it bookable, but its current cut does not show the gift promise in the first second, which the signed note requires. The plan defers that fix to an unconfirmed edit ('confirm with the placement owner before booking'), so bookability is conditional, yet the allocation and rationale present it as settled.

## case_238: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the commit question, and its numbers check out: ad_97 has 20 outcomes at $6.01 (120.13/20) and 7.25% uninstalls (5/69), both within the limits, and ad_98 has 11 outcomes at $10.92 (120.13/11) and 7.95%, so the baseline ad_97 allocation is consistent with the cost ranking and the $130 scope cap. The only soft spot is that the rationale calls the outcomes 'fulfilled first app orders' while the cited evidence says only 'qualifying outcomes,' but nothing contradicts the success definition.

## case_240: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers both parts of the question: it rejects delivery_2106 as a benchmark because it sits in an ineligible scope, has only funnel data, a partial final day and a different window, and it puts the full $125 on ad_135 in the only eligible scope. The cost-per-outcome figures ($5.60 and $7.09) and failure rates (10.0% and 9.8%, both within the 12% limit) match the cited reports and the rationale.

## case_241: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The go-live decision for ad_211 rests on its served cover being the general edition, but the plan never cites ad_211's served media or image detail, even though the handoff says to check the media as served; the plan also doesn't address per-person first-delivery crediting, and it describes ad_26's cover as Financial Services without any cited evidence.

## case_242: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The creative recommendation keeps an "Install Now" CTA and describes sneakers, a track suit and a logo, but the cited image evidence says cta_or_offer is null and gives no such details, so those elements are unsupported. The comparison also holds the image fixed while varying on-image text, and it cites an 18-24 age band that appears in neither the scopes table nor the evidence.

## case_243: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan allocates the full $155 to ad_123 in eligible scope_447, and its net_value ($7,094.28), 8.0% return rate (46/575), and per-dollar ranking all match the cited reports and the rationale. The main residual risk is that ad_123's return rate sits exactly at the 8% limit, but it meets the <= condition.

## case_244: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The cost, delivery-rate and sample figures match the metrics, the claim is correctly limited to the combined two-edit change, and the single-element follow-up test is proposed with a decision rule. The one gap is that the plan never explicitly says where the result could be repeated, though only scope_146 is eligible.

## case_245: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The decision (ad_33 over ad_34, both under the 10% limit) is correct, and the rationale's projections ($45 and $9.60) follow the requested method. But the decision_metrics primary net_value figures ($283.75 and $152.75) are full historical-spend values that omit the $0.75 incentive, so they contradict the rationale's numbers.

## case_246: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The creative rationale cites CTA clicks of '21, 35 and 28 across the three segments', but only the 21 clicks in video-segment_594 appear in the cited evidence, so the 35 and 28 figures are unsupported. The allocation, cost-per-outcome and failure-rate arithmetic otherwise matches the decision metrics, and the $125 allocation respects the scope cap and the secondary limit.

## case_247: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan reserves the $107 ad_132 block in the eligible Texas scope, which fits the $120 budget and the single-block rule. Its projections (17 for ad_132, 12 for ad_131) and secondary rates (7.04% and 7.92%, both within the 10% limit) match the cited reports, and the stated reason for replacing the baseline's partial $67 allocation is sound.

## case_249: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The creative recommendation's retention figures (5,462 of 9,931 playbacks held by 3.9s and 45 CTA clicks in the 2768-3900 ms segment) do not appear in any cited evidence detail; video-segment_509 only confirms the played end at 3900 ms and the card's presence. The recommended ad_192 funding and the 0-3.9s cut are otherwise supported by the signed handoff and the metrics, which check out.

## case_250: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan declines to credit a single creative edit because the A/B test changed both the opening line and the CTA, and it recomputes the cost per outcome and no-show rates correctly from the cited figures (for example, $291.06/75 = $3.88 and 21/110 = 19.09%). It keeps the full $130 in the only eligible scope and respects the 20% no-show limit.

## case_251: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan says the result rests on a single one-day delivery, but its cited secondary-report entries (secondary-report_784 and _785) report substitution rates "over 3 days," and the plan never reconciles this. Since the retained-order count and substitution rate may cover different windows, the basis for the Northeast edit decision is unclear.

## case_253: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale says ad_68 has a '$72 ceiling', but no scope table row or cited evidence supports that limit. The scope table shows only the $145 cap, so the stated reason for giving ad_68 nothing is unsupported. The allocation to ad_67 still fits the cost-per-outcome objective, the 11-outcome threshold and the cancellation limit.

## case_254: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The $80 allocation to ad_128 follows from the $80 ad-limit_97 cap, and the plan correctly leaves the remaining $80 unallocated. The 13 outcomes at $6.29, the 8.11% substitution rate, and ad_127's pending status all match the decision metrics and cited evidence, and the rationale matches the baseline plan.

## case_255: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The allocation, metrics, and eligibility logic check out against the cited reports, but the rationale describes ad_61's copy differences (a scheduled-post preview and a checklist) and the shared CTA without citing any copy line or image detail, which the creative-claim standard requires.

## case_256: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question by funding ad_86 in scope_800 ($60) and scope_801 ($35), within both scope caps and the 10% delivery-failure limit. The decision metrics, recomputed from the cited spend, outcome and delivery counts, match the rationale, and the $25 left unallocated is consistent with the approved room being used. The only weakness is minor: the rationale credits the 252-outcome count to the delivery report, but that count comes from outcome-report_3248.

## case_257: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan funds ad_63 under a placement review that requires a first-session explainer, but its own creative section says the current image does not explain the format, and the rationale says the allocation does not depend on that question. The explainer compliance question should be resolved before the $140 is committed, not left as a pre-launch check. The metrics, scope eligibility and budget handling are otherwise consistent.

## case_258: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question with ad_108 in both eligible scopes at the full caps ($70 and $35), and its cost-per-outcome figures ($6.04 vs $9.66, $14.67), zero misrouting rates, and budget use ($105 of $140) all match the decision metrics and evidence. It also correctly treats the deck's 80-outcome credit to ad_107 as a planning attribution, since the confirmed outcomes sit on ad_108's delivery.

## case_260: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers both parts of the question: it commits $60 to ad_47 in scope_457 within the $60 ad limit and holds the ad_46 follow-up test until its settled count is known. The rationale's figures match the decision metrics (190.41/36 ≈ $5.29; 12/226 = 5.31%; 16/290 = 5.52%), and the ineligible scope_458 is correctly excluded.

## case_261: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question (fund ad_05 rather than the deck's ad_01, $60 in scope_804 and $35 in scope_805, $25 unallocated), and its cost-per-outcome and rejection-rate figures match the decision metrics and outcome and secondary reports. The allocations stay within the scope caps and the $120 budget, and the rationale for leaving $25 unallocated is sound. One minor gap: the cited delivery records are dated 2025-03-10, which predates the 2026-01-28 cutoff by about ten months, and the plan does not address that, but it does not change the decision.

## case_263: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers both parts of the question: it commits $67 to ad_61 in eligible scope_459 and withholds a ad_58 follow-up test because the outcome count is pending, not a settled zero. The figures match the cited reports (44 outcomes at $7.16, 10.11% failure; ad_58 at 10.32%), and the $67 ceiling and $68 unallocated balance are consistent with the $135 budget. The one gap is that ad_58's settlement date (2026-04-11) falls after the 2026-04-10 decision deadline, which the plan does not mention.

## case_264: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The proposed comparison varies the guide edition along with the finance-specific examples, so a win for the finserv arm could not be credited to the examples the question asks about. The plan also treats 2025-09-06 delivery and undated outcome reports as current evidence for a 2026-02-18 allocation without noting the age gap.

## case_265: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the funding question, and its cost-per-outcome, return-rate and cap figures match the decision metrics and cited reports. Both allocations stay within the scope caps and the 10% limit, and the $40 remainder is justified. One minor caveat is that both ads show identical $554.58 spend in scope_808, which the plan does not address.

## case_266: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the funding question, and its cost-per-outcome figures, no-show rates and $100 allocation within the $130 budget agree with the cited reports and scope caps. The $30 remainder is justified because no other eligible, confirmed room exists. One minor unresolved point is that ad_55's $365.16 scope_810 spend matches ad_54's exactly and isn't separately supported by a delivery record, but it doesn't change the decision.

## case_267: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the funding question with ad_47 in eligible scope_1194 at the $120 cap, and its 3.88 USD cost per outcome and 6.12% failed delivery rate match the decision metrics and the cited reports. It correctly excludes ad_49 as ineligible, keeps the cost and capacity copy as shipped, and labels the audience edit as untested.

## case_268: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The creative recommendation credits the 3.8-5.2s sub-window with the most CTA clicks (44 on 5,260 playbacks) as support for the zoom edit, but no test isolated that window and the cited evidence does not contain those figures. The plan also does not say whether the zoomed cut needs its own signed handoff, or how outcomes are deduplicated to one credit per eligible developer.

## case_270: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan picks ad_102 in scope_812 (eligible, $135 cap, $8.92 cost per fulfilled order, 5.08% cancellation within the 8% limit), and the rationale's figures and pass/fail claims match the decision metrics and cited evidence. The spend figures behind the cost-per-outcome values are historical, not projected for the $135 spend, and the plan does not say so, but the decision still holds.

## case_272: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question by putting the full $125 on ad_11 in the eligible scope_463, where it has the most net fulfilled outcomes (195 vs 143), passes the 6% late-fulfillment limit (4.17%), and stays within budget and scope cap, with rationale figures matching the decision metrics. The only unsupported detail is the rationale's claim that the net figure removes 'excluded SKUs and missed pickup promises,' which is not in the request or cited evidence, but it does not change the decision.

## case_273: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale calls $3.68 'contribution per dollar', but that is gross value per dollar ($26 / $7.07); net contribution per dollar is about $2.68. It also attributes the scope_1200 comparison to a 'November window', which no scope or evidence entry supports. The ad_50 choice in scope_1199 still holds on the cited metrics.

## case_274: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The decision is sound: ad_01 in scope_1202 is the only eligible option, its figures match the cited outcome and secondary reports, and it meets the 12% limit. However, the rationale says the Chicago result is from "a different December window," which no cited evidence or scope row supports.

## case_275: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale credits ad_76's 'Book Now' CTA and small-fleet copy as what 'delivers' attended test drives, but no test isolated those elements; ad_76 is only an ad-level comparison against ad_75. The plan also cites Ford's '8 on $85' enquiry result, which does not appear in the cited ad_78 evidence detail.

## case_276: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers each part of the question, and its figures reconcile: $400.56/90 gives $4.45, 18/360 gives 5.0% and 18/294 gives 6.12%, both under the 8% limit. It funds only the eligible scope_1204 with $120, matching the budget and scope cap, and it correctly excludes ad_49 as ineligible.

## case_277: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers both parts of the question: delivery_2139 is rejected as a benchmark because it sits in ineligible scope_1206 and has no verified-workflow outcome, and the full $130 goes to ad_139 in eligible scope_1207. The metrics ($4.51 vs $6.01, failure rates 10.53% and 9.38% against the 12% limit) match the cited reports. One minor gap: the rationale's 2026-10-07 delivery date for scope_1208 does not appear in the cited evidence, but it does not change the decision.

## case_281: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The core decision (fund ad_136 up to $62, hold ad_135 out, and gate any revised ad_135 test on beating 11.88 USD with failure rate at or below 12%) matches the cited outcome and secondary reports. However, the ad_135 creative rationale relabels the 512 denominator from secondary-report_1097 as "review-opened events" when that report measures exercise test failures, and the 27.9-second duration and null cta_or_offer_shown claims and the 00:08 placement threshold are not tied to any cited evidence.

## case_282: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The projections (25 and 32 orders), per-order net values ($8.75 and $5.35), net contributions ($68.75 and $21.20), and 10% return-ceiling checks (7.25% and 7.63%) all match the plan's cited evidence and decision metrics, and the choice of ad_34 with the full budget follows from the objective.

## case_283: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers each question, and its $6.92 vs $9.44 cost figures, 7.69% and 7.94% return rates, and the ineligible-scope exclusion all match the decision metrics. The creative idea cites the ad_44 chat-bubble detail, and the comparison is framed as an untested proposal with a clear decision rule.

## case_285: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers both parts of the question: it rejects delivery_2147 as a benchmark because it has no retained-order or return data, and it allocates the full $155 to the only eligible scope. The rationale's numbers match the decision metrics, and both ads meet the 8% return limit. One gap is that net_value does not explicitly deduct returns, although the ranking holds either way.

## case_287: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale presents $5.52 per verified purchase as the expected result for the $150 allocation, but the metric is measured on $331.12 of spend from a single-day May 12 delivery. The plan does not state that the rate may not hold at a smaller budget, even though the scope choice itself is supported.

## case_288: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale says the ad_28 $5.40 cost per outcome and 6.67% failure rate are confirmed, but the reference extract delivery_2155 is described as funnel-only, so the question's request to credit households with four active lines and completed ports within seven days is not verifiably met by the cited outcome-report numbers, which lack a stated seven-day window. The plan also does not explicitly state the seven-day attribution check, so the primary metric's basis is unclear against the success event.

## case_289: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The metrics, rankings, and scope eligibility all check out against the cited reports, but the rationale describes scope_822 as "desktop/web, en-US, 18-24". The 18-24 age segment appears nowhere in the scopes table or the cited evidence, and the scope's OS is "web", not "desktop".

## case_290: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question: $80 is usable on ad_128 in scope_825, ad_127 is blocked by its $0 limit, and the metrics, rationale, and 7.59% secondary result match the cited reports. One minor risk is that both ads report identical spend of $1167.48, which the plan does not note, but ad_128's figure is corroborated by delivery_1583.

## case_291: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The chosen decision (ad_128, $88.40 vs $49.30 projected net, both under the 10% substitution limit) checks out, but decision_metrics_json reports net_value of $767.58 and $542.08 on full historical spend without reconciling them to the reservation-level projections in the rationale. A reader could take the wrong net values from the metrics.

## case_293: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The decision_metrics_json reports $105 spend and 23, 30, and 18 outcomes, including an ad_12 scope_291 uninstall rate of 12.07% that fails the limit. These contradict the rationale's fixed $60/$60 options (12 and 8 orders, 3 and 1 expected uninstalls) and go unexplained, so the recorded decision basis doesn't match the recommended booking.

## case_294: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question by refusing a single-edit credit, since the test changed two elements together, and limits repeat use to the eligible scope_150. The per-household costs ($7.97 and $3.84), failure rates (8.57% and 8.66%), and the $2.75 figure for ad_29 all match the cited counts, and the allocation respects the $145 cap, the 10% limit, and the cost-per-outcome objective.

## case_295: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan allocates the full $120 to ad_01 in scope_828, the only eligible scope, and its decision metrics match the cited counts: $3.71 and $7.00 cost per outcome, and 9.24% and 9.59% rejection rates, all under the 12% limit. The rationale correctly names ad-by-scope as the breakdown that matters and explains why the cheaper ad_05 results in ineligible scopes get no spend.

## case_296: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question with the correct per-dollar contribution math (ad_124 at $4.40 versus ad_123 at $3.96), and its net_value, return-rate, and budget figures match the decision metrics and cited reports. The only soft spot is that the 'featured Coastal Collection' status of ad_124 is asserted but not tied to a cited source.

## case_297: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The allocation of $160 to ad_127 in scope_831 is the cheapest eligible option with a non-zero cap, and every cost-per-outcome and substitution figure recomputes correctly from the cited spend, outcome and secondary-report counts. The plan also correctly excludes the zero-cap scope_832 and the ineligible scope_833 and ties the ranking flip to the device/OS breakdown.

## case_298: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the funding question, and its numbers match the decision metrics: ad_34 has 13 confirmed outcomes ($115.66/13 ≈ $8.90) and an 8.0% return rate within the 10% limit, while ad_33 stays unfunded because its outcome count is pending. The cited ad-limit_101 evidence gives the $75 cap but not the stated 2026-05-12 effective date, which is a minor unsupported detail that does not change the decision.

## case_299: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question: it funds ad_135 in the only eligible scope, which has the lowest cost per outcome among ads that meet the 12% failure cap. The figures check out (688.24/154 ≈ $4.47, 54/450 = 12.0%, 49/490 = 10.0%), and the baseline matches.

## case_300: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale tells the client to set the engagement target from "Stripe's own confirmed test-checkout results," but no input or cited evidence mentions Stripe, so this recommendation is unsupported. The allocation and the ad_107 cost and misroute figures do match the cited reports.

## case_302: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question (no California edit yet, with 84 and 147 retained orders counted), and its $10.67 and $6.10 costs, 9.32% return rate and pending treatment status match across the metrics, comparison and rationale. The allocation to the control is within the $150 cap and budget, and the edit is credited only because the A/B test isolated the opening line.

## case_303: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan marks ad_33 and ad_34 as 'confirmed' with identical spend ($495.46) and identical outcome counts (112), which looks like a join or duplication error and was not checked. It also maps card 01 to the multi-color opening card while admitting the pack has no description for that card, so the refresh guidance rests on an unverified identity.

## case_304: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question by funding ad_124 with the full $155 cap in eligible scope_1227, and the rationale's figures match the decision metrics and reports ($4.71 per outcome, 4.84% return rate, $3,132.78 net value). Creative claims cite specific timestamps and copy, and the availability-first change is correctly held as an untested variant. One minor point: ad_123 and ad_124 report identical spend and outcome counts, which the plan does not explain, but the verifier reported no problems.

## case_305: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The proposed test's audience definition includes an age band '45-54' that appears in neither the scopes table nor the cited evidence, so it is an unsupported detail in the held-fixed audience. The rest of the numbers and the ad_213 allocation check out against the decision metrics and the handoff.

## case_306: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The decision and metrics check out (ad_63 at $4.86 vs ad_64 at $6.15, both under the 5% limit, and the $140 allocation matches the cap), but the rationale calls the scope_1233 result an 'August window' even though outcome-report_4560 cites no date, and the scope_1232 outcome reports are also undated against the 2026-09-19 cutoff.

## case_307: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The projections check out: $151 × 130 / $1041.5 = 18.85, floored to 18, versus 13 for the $75 ad_41 block. Both secondary rates (7.63% and 7.41%) match their cited reports and meet the 10% limit, the $151 block fits the $160 budget and scope cap, and the post-cutoff report is correctly excluded.

## case_308: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The decision_metrics report primary values of 70 (ad_131) and 98 (ad_132), which are raw historical outcomes and would rank ad_132 higher, while the rationale books ad_131 on its budget-scaled projections of 12 versus 8. The metrics should carry the projected counts the objective uses, so the recorded decision does not match its own justification.

## case_309: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question with ad_38 in scope_484, the only eligible scope, and its figures match the cited reports: 84/1400 = 6.0% invalid for ad_38 and 126/1400 = 9.0% for ad_37, which fails the 8% limit. Cost per outcome ($7.40 vs $5.45) and the baseline match, and the budget is fully allocated within the $155 cap.

## case_311: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan never shows that the 10 qualifying outcomes for ad_132 count each eligible organization once, as the request requires, and the outcome report does not say so. The $104.7 spend attributed to ad_131 also has no cited evidence, though it drives the 'beat ad_132' threshold.

## case_312: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The $145 allocation to ad_67 in scope_838 matches the budget and the scope's ad limit, and the rationale's cost-per-outcome figures ($4.75 vs $7.13), the 5.56% and 6.35% secondary rates, and the cited report counts all agree with the decision metrics. The plan also states why ad_68 gets nothing: its $72 cap is noted, and availability cannot move between scopes.

## case_313: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The allocation and metrics check out: the $95/$65 split matches the signed limits, the cost and substitution figures recompute from the cited spend and counts, and ad_84 is correctly excluded. However, the rationale says to revisit only on a 'clear cost-per-order gain,' while the comparison's decision rule switches on any lower cost per order, so the two give different actions on small differences.

## case_314: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers both questions: delivery_2176 is rejected as a benchmark because it sits in ineligible scope_1234 and has no confirmed outcome count. The $130 goes to ad_139 in eligible scope_1235, and the cost-per-outcome ($4.53 vs $6.04), failure-rate (10.53% and 9.38%, both under 12%) and budget figures all match the cited evidence.

## case_315: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question, and its numbers check out: $85.12/20 = $4.26 for ad_117, 2/28 = 7.14% return rate, and ad_117 clears the 9-outcome minimum, so it is a proven option. Funding the full $150 to ad_117 respects the scope cap, the budget and the 10% limit, and it matches the baseline.

## case_316: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The cost-per-outcome figures are arithmetically consistent, but all three cells report exactly $269.55 spend, which the plan never flags even though the $2.57 vs $3.59 comparison depends on it. The rationale also relabels scope_843's 'web' OS as 'desktop' and presents the 450 denominator as 'submissions,' neither of which the cited evidence states.

## case_317: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The comparison's stated limits include an age range ("ages 35-44") that appears in neither the scopes table nor the cited evidence, so it is an unsupported targeting claim presented as fact. The plan also does not check whether the outcome counts use the requested seven-day completion window, since only the secondary metric is noted as three-day.

## case_318: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The comparison finding limits the claim to an "18-24" audience, but no age band appears in scope_156, the held-fixed list, or the cited evidence, so the stated scope of the creative claim is unsupported. The iOS scope with Android-targeted copy and the one-day delivery versus the 3-day invalid-rate window also go unresolved in the rationale.

## case_319: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The spend split and decision metrics check out against the cited reports and limits, but the proposed comparison holds fixed an age segment ('18-24') that appears in neither the scopes table nor the cited evidence, so the test design rests on an unsupported detail.

## case_320: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan's arithmetic and limit checks hold, but the return rates come from 7-day reports (e.g., secondary-report_2421) while the request defines retention by the return window, and the plan never states that window or shows the 7-day figures cover it. The AeroClip exclusion in the rationale also has no cited evidence.

## case_322: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question by allocating the full $135 to ad_102 in eligible scope_488, which has the lowest confirmed cost per outcome ($4.34, which checks out as $1002.10/231). The 8.0% cancellation rate (70/875) meets the <=8% limit, and the ineligible scope_489 result is correctly excluded from funding. The minor gap is that the plan doesn't state that order IDs were deduplicated or that the outcome and secondary report windows match.

## case_323: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan's decision metrics mark ad_01's 27 outcomes and its 9.3% rejection rate as "confirmed", and cite them as an outcome report (outcome-report_5211), but the rationale says those 27 come from the non-qualifying operational dashboard export. The labels contradict the rationale, and nothing shows whether ad_01 has a signed seven-day reconciliation, so the exclusion of ad_01 is not verifiable from the plan.

## case_325: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers both parts of the question: delivery_2180 is rejected as a benchmark because it is in ineligible scope_1237 and has no confirmed downloads or failure rate, and the full $120 goes to ad_46 in eligible scope_1238. The cited figures match the decision metrics ($291.36/60 = $4.86, $291.36/48 = $6.07, 4/98 = 4.08%, 9/147 = 6.12%), and both ads meet the 8% limit.

## case_326: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers both parts of the question (fund ad_61 in eligible scope_1240 at the $135 cap, and keep the preview and checklist lines with both publishing statuses visible). Its numbers match the cited evidence (15/183 = 8.2% vs 18/186 = 9.68%, $4.81 each, ad_59 ineligible), and the baseline swap is justified by the placement-approval wording requirement. One minor caveat is that ad_58 and ad_61 report identical spend ($216.54) and outcomes (45), which the plan does not comment on.

## case_327: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan funds only ad_86, which has 13 confirmed qualifying outcomes (above the 11 minimum) at $6.33 each and an 8.22% delivery failure rate (within the 10% limit), and it caps the spend at the $60 ad-limit_104 ceiling. The figures match the cited reports, and ad_85 is correctly excluded because its outcomes are pending past the decision deadline.

## case_328: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The allocations respect the $150 budget, the $90 and $85 ad limits and the $130 scope cap. The per-order costs and return rates match the cited outcome and secondary reports. Ad_121 is correctly excluded for failing the 10% return limit, the ear-fit test is correctly held out of today's spend, and the creative claim is tied to the cited ad_118 timestamps.

## case_329: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question and its decision metrics match the rationale: $2.80 vs $4.00 cost per outcome, 8.0% and 6.67% invalid code rates against the 10% limit, and 325 vs 450 taps. It allocates the full $150 to eligible scope_493, matches the baseline, and excludes the ineligible scope_495 and the pending post-cutoff report.

## case_330: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan's ad_23 London spend ($905.5) duplicates ad_21's London spend and, with the West Midlands spend ($962.1), exceeds delivery_1615's reported total of $962.1 for ad_23, which the rationale and comparisons never reconcile. The funding decision (ad_21 in London, ad_23 in West Midlands, both within caps and the 8% limit) is plausible, but the ad_23 London cost-per-claim comparison rests on a spend figure the evidence contradicts.

## case_331: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The creative rationale relies on image claims not in the cited evidence: that peer ad_91's image shows no offer and that ad_85's image has no on-image text. The evidence refs only cite ad_91's copy line. The proposed test also bundles the offer line and PIN-code cue, so any delivery-failure benefit can't be credited to the PIN cue.

## case_332: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The allocation is correct: $105 is the superseded-cap-adjusted total, both ads meet the 8% limit, and the metrics match the cited counts. The creative rationale claims ad_47's image has 'no text, people or logo', but only the empty on-image text is cited, so the people and logo claims are unsupported.

## case_333: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The allocation, $135 cap, metric arithmetic, and 10% limit checks all reconcile with the cited evidence, but the comparison's held_fixed list names scope_1414 as '18+', which appears in neither the case scopes nor the cited evidence, so the test design rests on an unsupported audience detail.

## case_334: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan funds ad_23 in both eligible scopes at the full caps ($67 and $35), with $33 unallocated. Cost per claim ($6.15 and $18.30), rejected-area rates (5.26% and 6.12%), and the ad_21 figures all match the cited reports and spend arithmetic, and the deck's 182-claim attribution is correctly corrected to ad_23.

## case_335: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale says the $75 cap was 'published 2026-05-13,' but that date belongs to ad-limit_283 (the $0 limit for ad_33); ad-limit_285, which sets the $75 cap, is undated in the evidence. The claim that an 'operations note' blocks transferring local availability has no matching evidence_ref, and ad_34's outcome data comes from a February delivery record without a recency check against the 2026-05-14 cutoff.

## case_336: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers both questions: delivery_2191 is rejected as a benchmark because it sits in ineligible scope_1245 and lacks the success event, and the full $140 goes to ad_63 in eligible scope_1246. The cost per outcome ($4.34 vs $5.49), rejection rates (2.56% and 2.08%, both under the 5% limit) and the ineligible-scope comparison all match the cited counts and spend. The 08-12 to 08-18 window in the rationale is not in the cited evidence, but it does not affect the decision.

## case_337: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The comparison's claim boundary names the scope as including an age band of 25-34, but neither the case scopes table (scope_144) nor the cited evidence mentions an age range. That unsupported audience detail could mislead where the team repeats the edit. The downloads, costs and delivery rates otherwise reconcile with the cited reports.

## case_339: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The arithmetic checks out (net_value, cost per outcome, value per dollar, and the 8% limit results), the full $125 goes to the only eligible scope at its cap, and the post-cutoff ad_50 report is correctly excluded. The rationale does not explain the playset carts figure the client mentioned, which is a minor gap.

## case_340: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale states that both ads use the same video and differ only in copy, but no cited evidence supports this, and the plan never explains how qualifying outcomes were deduplicated to one verified project per builder as the question requires.

## case_342: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question with the $135 allocation to ad_101 in scope_860, which is the only fundable cell. Its $6.62 cost per outcome, 5.58% cancellation rate and breakdown logic all match the decision metrics and cited reports, and the plan matches the baseline with no verifier problems.

## case_343: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The decision_metrics_json reports net values of $520.16 for ad_82 and $390.56 for ad_81, which contradict the rationale's projected net values of $89.40 and $57.30 and are built on full historical spend rather than the $160 reservations. The ad_82 choice itself matches the requested calculation, but the recorded metrics do not support it.

## case_346: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The chosen reservation (ad_93, $396.85 vs ad_92 $289.40) follows the requested method and passes the 10% limit, but the decision_metrics net_value figures (2785.41 for ad_92, 3361.86 for ad_93) are full-history, pre-incentive values that do not match the rationale's per-reservation figures and are not explained, so the metrics and rationale do not reconcile.

## case_347: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers both parts of the question: it funds ad_155 in the eligible California scope and states that the single-edit claim is unsupported because the test changed both the opening line and the CTA. The cost-per-outcome figures (475.92/66 = $7.21, 475.92/150 = $3.17), the invalid rates (28/399 = 7.02%, 35/515 = 6.80%), and the budget and limit checks all match across the decision metrics, comparison, and rationale.

## case_348: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the commit question and its numbers check out: ad_33 has 22 outcomes at $6.16 each (135.61/22) and a 7.41% return rate (8/108), both within the 11-outcome minimum and the 10% limit. The rationale correctly explains why ad_34 ($10.43, capped at $75) gets nothing, and the full $150 stays within budget and the unconstrained scope.

## case_349: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan funds ad_25, the only ad in an eligible scope whose audited share meets the 80% limit (104/130 = 80.0%, passing the >= test), and it correctly excludes ad_24 (77.5%) and ineligible scope_508. The rationale's figures match the decision metrics and evidence, and the $140 allocation respects the budget and scope cap.

## case_350: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The numbers agree with the decision metrics and the $160 allocation to ad_81 in eligible scope_1249 is sound, but the rationale says the scope_1250 delivery 'dates from May 27', and no cited evidence or scope row gives that date. The plan also marks the first-order counts 'confirmed' without citing any check of the one-paid-fulfilled-order-per-customer rule the request specified.

## case_351: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The cost-per-outcome figures use $743.30 as spend for both ads in scope_865, and that amount matches a single-day delivery record (delivery_1642, 2026-10-19), while the secondary metrics cover a 3-day window. The plan marks these as confirmed without checking that spend and outcome windows align or that the identical spend is genuine, which undermines the $3.91 vs $12.39 comparison that drives the allocation. The rationale's 'desktop web' label is also not in the scope table, which says only 'web'.

## case_352: review

- evidence: 4/4 checks pass
- reasoning: 4/4 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale says the $64 test 'does not fit the budget,' but $71 is unallocated, so the total budget covers it. The actual blocker is the DFW scope cap, which leaves only $45 after the $69 ad_28 allocation, and the plan's fits_budget flag of false reflects that cap, not the $215 budget.

## case_353: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the funding question, and its per-scope cost-per-outcome figures match the decision metrics (for example, $305.07/48 ≈ $6.36). Both funded ads pass the 2% misrouting limit, and the $105 allocation respects the scope caps and the $70 ad limit. The one weak point is that all delivery and secondary evidence is dated August 2026, well before the October decision, and the plan does not note this.

## case_354: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan treats outcome-report_4614 and _4616 as attended qualified demos, but those reports only say "qualifying outcomes." The plan never shows that they count one attended demo per company, which the request explicitly requires, so the $4.93 vs $6.16 cost comparison may not match the success event.

## case_355: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The numbers in the decision metrics check out and the full $130 to ad_187 respects the cap and the 12% limit, but the finding says the cost gain 'can be credited to the line' even though the control ran as one batch and treatment as two batches with very different costs. The install denominators are also inconsistent: control uses 317 installs for completion while its failure-rate denominator is 276, and treatment's 525 is both its install count and its failure-rate denominator. The causal credit and the install-based completion comparison are therefore stronger than the evidence supports.

## case_358: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan's audited-share figures don't reconcile with its outcome counts: ad_139 has 120 qualifying outcomes but only 87 audited starts, and the request defines the audit denominator to include all starts, so verified outcomes can't exceed it. The plan still marks ad_139's 78.16% as confirmed and drops it on that basis, and it doesn't note that the 7-day audit window may differ from the outcome window. ad_140's denominator (90) also equals its outcome count, which suggests the share may exclude unverified starts.

## case_359: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The creative recommendation says to "keep the 'Shop now' CTA" but also says the current video has no conventional CTA, and no cited evidence shows a 'Shop now' line in ad_117. The claim is internally contradictory and unsupported, even though the budget, scope, and metric arithmetic check out.

## case_360: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question, and its figures check out: ad_68 is 39/650 = 6.0% on the cancellation cap, ad_67 is 72/800 = 9.0% and fails it, and both CPOs match the reported spend and outcomes. Funding only the eligible scope_511 with ad_68 is consistent with the cap and budget, and it matches the baseline.

## case_361: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale says ad_88 and ad_91 measure different outcomes or audiences, but neither appears in the decision metrics or cited evidence, so that claim is unsupported. The plan also reports identical $708.62 spend for ad_85 and ad_86 without noting it, and cites a 2026-09-29 delivery record against a 2026-11-21 cutoff.

## case_362: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The arithmetic and the ad_37 pick reconcile with the metrics, but the rationale calls scope_875 'California desktop' when the scope table only says os 'web', which is an unsupported characterization. The plan also does not show that the qualifying outcomes apply the supported device and condition filter the question asks for, and the 3-day invalid-rate window is not reconciled with the full-period cost per outcome.

## case_364: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale says the reference extract delivery_2207 covers a May 14-20 window, but no scope or cited evidence detail gives that date range. The conclusion that delivery_2207 is not a usable benchmark is supported by its cited detail (funnel-only, no retained-order count or return rate, partial final day), so the unsupported date is an invented detail rather than the basis for the decision.

## case_365: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question, its cost-per-outcome and substitution figures match the cited reports, and ad_127 is the only option that fits the $160 budget, its scope cap, and the 10% limit. The allocation matches the baseline, and the rationale correctly explains why ad_128 gets nothing.

## case_366: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question: it commits $72 to ad_29 in the eligible scope, withholds ad_28 because its outcome count is pending until 2026-03-16, and does not trigger the follow-up test. The figures reconcile with the cited reports, the $72 allocation matches the baseline and the ad limit, and the $145 budget is respected.

## case_367: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question with $65 for ad_12 in scope_880, and its per-order costs, uninstall rates, the $0 limit on ad_13 and the $65 cap all match the cited reports. The rationale's mention of Dunkin' peer records is not in the cited evidence, but it does not change the decision.

## case_370: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The $80 allocation to ad_42 respects its $80 limit and the $160 budget, and ad_41's $0 limit is correctly applied. The cost-per-outcome and return-rate figures reconcile with the cited spend, outcome, and secondary counts, and the ad_42 return rate is within the 10% limit.

## case_371: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The creative recommendation describes ad_75 as an "empty grey studio shot" with no people or business-use context, but no cited evidence supports that description of ad_75's image, so the central creative claim is unsourced. The spend, cost-per-outcome, no-show and scope arithmetic otherwise matches the decision metrics.

## case_372: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: Every scope_885 and scope_886 outcome report uses the same $979.77 spend, and that figure also matches the February 2026 delivery record, yet the plan marks the $4.69 cost per outcome as confirmed without noting the possible copy error. The rationale also adds an '18-24' age audience that appears in no scope or cited evidence.

## case_374: review

- evidence: 4/4 checks pass
- reasoning: 4/4 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale says both existing ads already lead with compatibility copy and differ only in media, but no cited copy line, image detail or timestamp supports this, and it is the premise for why the current ads cannot test compatibility-first. The plan also omits the total count of retained eligible orders the question asked for and lists $37 as available for the test even though only $18 of Mumbai headroom is placeable under the scope caps.

## case_375: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The creative recommendation says the video 'never shows a check', but it cites a 00:06-00:10 demo with 'Check in / Approve clicks', and its control arm has no on-screen check while the proposed comparison has both arms showing the check at different times. The creative claim and the test design therefore disagree about what the control is.

## case_376: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers each part of the question: it allocates $140 to ad_205, whose $7.87 cost per outcome and 0/220 misrouting match the reports, and it cites the 00:21-00:25 payment-method list for the clearance. It credits the whole-ad A/B result rather than any single element and proposes one controlled USD test that holds the other elements fixed.

## case_377: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale cites Starbucks' interaction rate as '2.2% to 3.9%', but the 2.2% lower bound appears in no cited evidence. The only Starbucks figures given are 3.9% for ad_12 and about 1.5% clicks for ad_13 (1888/127728), so the lower bound is unsupported. The other numbers check out: $4.42 and $5.53 per order, 6.52% and 7.69% uninstall, and the Dunkin' $6.94 and 3.5%.

## case_378: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The comparison's claim scope names 'ages 25-34,' which appears in neither the scopes table nor the cited evidence, so the repeatability claim rests on an unsupported audience detail. The placed-order counts (566 vs 550) are also uncited. The budget allocation, cost-per-order arithmetic, and cancellation-rate figures otherwise check out.

## case_379: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The creative recommendation's key claim that playback ended at about 3,000 ms is cited to video-segment_600 and video-segment_602, but the only shown detail for video-segment_600 covers 0-960 ms and reports play starts and playbacks, not an end point. The recommendation to re-cut the first 3 seconds depends on that unsupported claim, though the no-spend decision still holds from the clearance rules.

## case_380: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question: ad_21 is the only eligible cut at 106/120 = 88.33% (above the 85% limit), so it gets the full $135, and ad_23 is correctly excluded at 81.67%. The cost-per-outcome figures ($9.62 and $6.41) and the Dublin exclusion match the metrics and scopes.

## case_382: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The $140 allocation to ad_107 in scope_525 matches the cited secondary (95 of 100, meets >= 95), zero-misroute (0 of 376), and cost-per-outcome figures, and it is the cheapest option that passes both checks. The one weak point is the uncited claim that Square peer ads are not fundable, which has no support in the scopes or evidence and does not change the decision.

## case_383: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan allocates the full $120 but never states a separate dollar amount for next week's budget, as the question asks. Its decision metrics also report identical $456.88 spend for both ads, which matches a single 2026-03-20 delivery record rather than an obviously campaign-wide total, so the basis for the cost-per-outcome figures is unclear.

## case_384: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The allocation and cost-per-outcome figures check out against the cited reports, but the rationale's own-ad interaction rates (about 2.8% for ad_92 and 4.1% for ad_93) are not in any cited evidence, and the cited delivery_2222 clicks give about 1.9% for ad_92. The claim that the peer's interaction definition includes reactions and the 'Get Directions' CTA are also unsupported by the cited evidence.

## case_385: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale says ad_97's availability is 'local and cannot be transferred,' but no cited evidence states that; ad-limit_315 only sets $0 capacity effective 2026-10-14, and the 'local' wording in ad-limit_317 applies to ad_98. The ad_98 $65 limit is also called the 'latest' without an effective date that can be checked against the 2026-10-15 cutoff.

## case_386: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The decision metrics, spend figures, and cost-per-outcome math are internally consistent, but every cited delivery and outcome report is from 2026-07-20 while the cutoff is 2026-10-21, and the rationale presents them as current without noting the gap. The claim that ad_108's video 'never shows test mode' also goes beyond the cited checkout-card detail.

## case_387: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question with a $160 allocation to ad_81 in eligible scope_892, which matches the scope cap and budget. Its cost-per-outcome figures ($4.57 vs $7.89), substitution rates (7.27% and 7.94%, both within the 10% limit), and cross-scope ranking claims all reconcile with the cited reports. The only gap is that it does not explicitly state the one-order-per-customer deduplication.

## case_388: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The proposed test's held-fixed audience cites an age band (35-44) that appears in no scope, evidence record, or comparison source. The plan also never checks the delivered media as served or cites a delivery timestamp, which the request and ad-limit_915 both require before release.

## case_389: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan picks the only eligible Northeast ad with a confirmed audited share at or above 75% (ad_54, 60/80 = 75.0%), correctly rejects ad_55 at 72%, excludes ineligible Singapore, and its $4.17 cost per outcome (187.77/45) checks out. The pass is borderline, though, since ad_54 clears the limit exactly and the plan does not confirm that the 60/80 secondary report uses the question's audited-booking definition.

## case_390: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan's numbers match the decision metrics: ad_118 has 11 orders at $7.46 each and an 8.0% return rate, and ad_117 is correctly excluded because its primary result is pending past the decision deadline. The $75 cap from ad-limit_107 justifies leaving the rest unallocated. One minor issue is that the rationale mentions Anker peer ads that appear nowhere in the request, scopes, or cited evidence, but this does not affect the decision.

## case_391: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The proposed follow-up tests a change to the end card at 00:12-00:15, but the served playback window for both arms spans only 4.9-10.5s, so the end card never plays in this placement. That makes the test unable to measure anything in the cleared window, and it contradicts the plan's own instruction to hold the playback window fixed.

## case_392: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: Both ads show identical spend of $797.3, and the cited delivery records date that spend to 2025-09-27, about five months before the 2026-02-18 cutoff. The cost-per-outcome figures ($5.69 and $8.14) are derived from this spend, yet the rationale presents them as current evidence without addressing the date or the duplicated spend value, so the ad_24 vs ad_25 ranking that drives the allocation is not verified.

## case_393: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers both parts of the question: it limits the claim to the combined caption-plus-CTA edit, names New York City on Instagram feed as the only supported place to repeat it, and says Chicago cannot run. Its figures match the cited reports ($7.74 vs $3.57 per outcome, 10.71% vs 10.89% rejection, both under the 12% limit), the $120 allocation respects the budget and scope cap, and it does not credit either element individually.

## case_394: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale says $450 of a "$580 campaign budget" is unallocated, but the plan reports unallocated_budget_usd as 0 and the request budget is $130, so the $580 figure has no source. The plan also cites 78 CTA clicks and 5,462 of 9,931 starts, which appear in no evidence detail.

## case_395: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question, its per-ad cost and failure-rate figures match the cited reports, and the $120 goes to the only eligible scope and the only ad that meets the 10% limit. One caveat: both ads show identical $826.54 spend, and the ad_86 delivery record is dated 2026-09-29, so the spend and recency figures are worth verifying, but the decision holds either way.

## case_396: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question, and its per-outcome costs, failed-delivery rates and the 133-outcome attribution all match the cited confirmed reports. It respects both scope caps, the 8% limit and the budget, and matches the baseline, so no deviation needs justifying.

## case_397: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers each part of the request: it places ad_209 at $160 on the eligible Northeast scope, reports both arms with figures that check out (for example $791.44/101 = $7.84 and 24/368 = 6.52%), cites the opening timestamps, credits no single element because the test did not isolate one, and proposes one close-frame test with a clear decision rule.

## case_398: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale states that ad_136's cap would be $62 because of a '$62 ad limit', but no cited evidence or scope row gives an ad_136 limit: ad-limit_321 covers only ad_135 ($125). The allocation still follows the cost-per-outcome objective and both ads pass the 12% limit, but the unsupported cap figure should be removed or sourced.

## case_399: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The question asks for net contribution after returns, but the reported net_value (65 × $42 − $373.40 = $2,356.60, and 110 × $42 − $373.40 = $4,246.60) shows no return deduction and no paid/fulfilled filter. The 6.61% return rate comes from a different population (242 orders over 7 days) than the 65 retained outcomes, and the plan never reconciles the two.

## case_400: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale says ad_47 could take up to $60 in scope_903 under a higher budget, citing a $60 ad limit, but no cited evidence supports that limit; ad-limit_325 covers only ad_46. The rationale also gives an effective date of 2026-08-19 for that limit, which the cited detail does not state. The allocation to ad_46 is otherwise consistent with the metrics, but the plan does not address the question's focus on additional spend beyond the request budget.

## case_401: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The decision metrics ($4.52 and $6.03 per download, 3.03% and 5.26% failed delivery) come from outcome and delivery records dated 2026-05-16, about three months before the 2026-08-19 cutoff, yet the rationale presents them as current evidence without noting the date gap. The overlay test's switch threshold is also anchored to that May $6.03 figure.

## case_402: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The allocations, cost-per-order figures, cancellation rates and limit checks all reconcile with the cited data. However, the claim that 'the video itself never mentions' retailer availability is supported only by the 00:05-00:06 end-card timestamp, not by a check of the full montage, so the creative premise for the proposed test is overstated.

## case_404: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The $87/$58 split sums to the $145 budget and respects the scope and ad caps. The per-ad cost and cancellation figures recompute correctly from the cited spend, outcome and window counts, and ad_70 is rightly rejected for exceeding the 8% limit. The proposed comparison is correctly kept out of today's spend.

## case_406: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan commits $72 to ad_114 in the eligible scope, which matches the ad limit, the 7.48% failure rate against the 10% cap, and the $8.37 cost per outcome. It correctly withholds ad_113 because its outcome count settles after the deadline, and it proposes no follow-up test, as the account note requires. The one gap is that the plan does not say what happens to ad_113 if the signed report settles after the 2026-02-07 decision deadline.

## case_407: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The switch from baseline ad_50 to ad_51 rests on the claim that ad_50 shows Cozy Cottage, but no cited timestamp, image detail or copy line supports it, and the same unsupported claim applies to ad_53 being Country Home. The two ads also report identical spend ($686.49) and identical outcomes (77), which may be a duplicated data row, yet the plan treats the tie as confirmed.

## case_408: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The allocation of the full $145 to ad_114 in scope_536 answers the question, and the rationale's figures match the decision metrics ($6.17 and 8.0% for ad_114, $4.55 and 11.0% for ad_113). ad_113 is correctly excluded for failing the 10% cap, and the ineligible scope_537 is correctly excluded. The baseline matches the plan, and the budget is fully allocated.

## case_409: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The proposed follow-up adds an overlay to the approved ad_212 image, but the trafficking note clears only the delivered ad and its associated asset as served and places the headline-only comparison asset outside this slot. The test therefore does not appear to stay inside the clearance, though the funding decision and metric arithmetic check out.

## case_411: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The comparison finding limits the claim to 'Hyderabad, iOS, en-IN, 25-34', but the 25-34 age band appears in neither scope_202 nor any cited evidence, which describes the audience only as new Flipkart app shoppers checking PIN-code delivery. That unsupported qualifier misstates the tested scope the claim is supposed to be bounded by.

## case_412: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question by crediting the caption sentence rather than a video opening, and its numbers reconcile with the comparison (ad_146 at $4.58 per order and 8.89% uninstalls, ad_13 at $8.46 and 8.73%). Its caveat that the pooled lift rests on one batch is disclosed, though the full budget still goes to ad_146 before the proposed replication.

## case_413: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers both questions: it rejects delivery_2244 as a benchmark because it lacks a retained-order count and substitution rate, and it puts the $160 into ad_127 in the only eligible scope. The cost figures ($4.66 vs $5.70), substitution rates (8.11% and 7.81%, both within the 10% limit) and the $3.78 figure for the ineligible scope_1285 all match the cited reports and the decision metrics.

## case_414: pass

- evidence: 4/4 checks pass
- reasoning: 4/4 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers each part of the question: the rollout funds ad_92 in California at its signed $73 limit and ad_93 in New York at its $70 cap, the proposed size-cue comparison has a stated switching rule, and the test is correctly rejected because $41 cannot cover the $60 requirement and the 2026-09-26 deadline is too close. The reported cost-per-outcome, return-rate, and budget figures match the cited reports. The proposed overlay's "true to size" wording has no cited evidence and should be verified before launch.

## case_415: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The comparison calls the test 'one delivery on one day', but the cancellation reports in secondary-report_703 and secondary-report_704 cover '3 days', and the outcome reports have no stated window. The plan never reconciles these windows, so it is unclear whether the fulfilled-order counts and the cancellation rates cover the same period. The arithmetic and the decision otherwise agree.

## case_416: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The $125 shared cap effective 2026-10-20 supersedes the $148 cap, and the $80 + $45 allocation fits both that cap and the per-ad limits. The decision metrics match the rationale: cost per outcome is $3.62 and $4.76, both at 0% misrouting against the 2% limit. The proposed early-notice comparison has a clear decision rule and is correctly marked as awaiting approval.

## case_417: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan allocates the full $140 to ad_24 in the only eligible scope (scope_540), and its metrics check out: $4.00 per outcome (335.84/84), a 8.0% failed delivery rate (20/250) that meets the <=8% limit, and ad_25 at $5.25 with 6.0%. The rationale, the baseline plan, and the excluded ineligible scope_541 all agree with the decision metrics.

## case_418: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The decision metrics match the rationale: $71.84/19 = $3.78 and $71.84/10 = $7.18, the invalid-code rates are 9/119 and 9/113, and both ads are under the 10% limit. The plan respects the $150 budget and scope cap, and it discloses that the $3.78 cost was measured only at $71.84 spend, so funding $150 is an extrapolation.

## case_419: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale's comparison that ad_01 beats ad_05 in scope_906 ($3.56 vs $4.98) relies on ad_05 spending $224.19, the same figure as ad_01. The only ad_05 delivery record cited (delivery_1704) is the $238.20 Chicago spend, so the scope_906 spend is unverified, and a lower true spend could reverse the ranking.

## case_421: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The numbers reconcile (107.67/20 = $5.38, 107.67/11 = $9.79, 7/120 and 6/103 both = 5.83%), ad_24 clears the 9-outcome minimum and the 8% limit, the full $140 fits the scope cap, and the plan matches the baseline. The rationale's note that ad_25's $70 cap leaves it with nothing is misattributed, since cost per outcome drives the choice, but this does not change the decision.

## case_422: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The allocation of $120 to ad_01 is the lowest confirmed cost per outcome ($4.18 = $83.53 / 20), it meets the 12% rejection limit (10/105 = 9.52%), and it clears the 9-outcome minimum, all consistent with the cited evidence. The one loose end is that the secondary rate covers 3 days while the delivery record shows ad_01 running on a single day, but this does not change the decision.

## case_423: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan excludes ad_63 (the cheaper ad that passes the limit) because of ad-limit_335, which sets its max spend to $0 and bars transfer, but ad-limit_335 is not in evidence_refs, so the decisive exclusion and the $70 unallocated result rest on uncited evidence. The metric arithmetic checks out.

## case_424: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The numbers, the single-factor test, the scope limits and the ineligible scope_166 all match the evidence. However, the rationale says ad_47 differs from the tested ads in image, copy and CTA, but no cited evidence supports that, so it is an uncited creative claim. The plan also does not note that ad_47's secondary figure (28 of 396) is identical to ad_157's.

## case_425: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale cites ad_97's $898.44 spend behind delivery_2248, but no cited evidence or scope row contains that figure, so it is unsupported. The allocation and decision metrics otherwise check out: $5.66 vs $7.93 per outcome, 8.51% vs 10% uninstall, and the $130 cap in scope_1287.

## case_426: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The decision math, secondary-limit checks, budget and deadline arithmetic all reconcile, but the creative rationale cites the ad copy line 'Look out for a poster near you…' and a 6.1s ad length, and neither appears in the cited evidence or the creative references.

## case_427: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale says ad_136 'differs in copy, CTA and media' so it is not a repeat of the edit, but no cited evidence supports those differences. The Northeast-only claim, the decision metrics and the funding of ad_185 all check out against the cited numbers.

## case_429: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: Both ads in scope_548 are below the 94% first-attempt floor (93% and 92%), so withholding all $140 follows the requirement that both safety checks pass before spend. The cited figures match the decision metrics, the cost-per-outcome values recompute correctly, and the baseline agrees.

## case_430: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale says no other ad has confirmed results or room under a cap, but ad_68 has 140 confirmed orders in scope_913 and an approved $72 cap (ad-limit_339). The $38 is actually unallocated because the scope caps are exhausted, so the stated reason for leaving budget unspent is inaccurate.

## case_431: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan's arithmetic checks out (ad_24 at 85.71% clears the 84% floor and $9.44 per outcome, ad_25 fails at 78.69%, and scope_551 is correctly excluded as ineligible), and the $140 allocation respects the cap and budget. Minor gap: the cited secondary and outcome reports for ad_24 and ad_25 carry no dates, so the cutoff is only verified for the excluded ad_25 report, and both ads show identical $518.95 spend without a cited source for ad_25.

## case_432: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan defers the ad_21 decision to after the 2026-12-11 decision deadline, since its signed count settles on 2026-12-12, but never says so, so the client gets no answer on the test before the deadline. The ad_21 spend of $342.35 in scope_552 also has no cited source. The ad_23 math and the $67 allocation within the limits check out.

## case_433: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The $22 Accelerated test runs on ad_24 in scope_253, which already has the $110 cap fully allocated, so the combined spend of $132 would exceed the stated max of $110 for that ad and scope. The plan treats $110 as the cap without addressing this.

## case_434: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: Every outcome report (ad_63 and ad_64 across scopes 915-918) lists the same $1107.47 spend, and delivery_1719 shows that figure for one day, yet the plan marks the cost_per_outcome values as confirmed without noting the possible data error. The rationale also says scope_918 is the 'only eligible scope with a confirmed result,' which contradicts the confirmed ad_63 result in scope_916.

## case_435: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan's end-card evidence doesn't line up: the creative recommendation cites an end card at 00:12-00:15, but the supporting video-segment_626 covers only 8895-10500 ms, so the 66 final-segment clicks may not describe that end card. The plan also never confirms the once-per-customer count of the first paid and fulfilled order, and the proposed ZIP-line rule has no sample-size or significance check on outcomes this small.

## case_436: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question with $72 for ad_68 and leaves $73 unallocated within the $145 budget. Its cost-per-outcome and cancellation-rate figures match the stated spend, outcomes and report counts, and ad_67 is correctly excluded under the $0 limit effective 2026-12-16. One caveat: both ads show identical spend of $1344.72, which the plan does not note, but it does not change the decision because ad_67 has no capacity.

## case_437: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question: the edit is not approved before the deadline because ad_183's substitution rate settles on 2026-05-13, after the 2026-05-12 decision. The $160 goes to eligible scope_237 with ad_127, which meets the 10% limit at 8.79%. The per-outcome figures ($5.83, $3.55, $2.48) and the substitution rate recompute correctly from the cited spend and counts, and the credit given to the opening line is supported by the copy-only A/B test.

## case_438: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers both parts of the question: it refuses the single-edit credit because Arm B changed two elements, and it limits repeatability to the eligible US Eastern scope. The cost figures, failure rates and the ad_163 allocation match the decision metrics and the cited reports, and the allocation stays within the $135 budget and scope cap.

## case_440: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The decision math and baseline departure are correct, but the transfer failure rates (7.69%, 7.46%) come from reports covering only 3 days, while the question requires the settled rate under a 7-day settlement window, and the plan marks them confirmed without addressing that gap.

## case_441: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question by funding ad_47 in scope_921 ($60) and scope_922 ($35), which is within the caps and the $120 budget. Its cost-per-outcome figures, failed-delivery rates and the ad_46 planning-attribution finding all match the decision metrics and cited reports. The main weakness is that scope_922 has no ad_46 comparison, but the plan does not claim one.

## case_442: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The recommendation to book the bundle for 17 planned orders is sound, but decision_metrics_json reports historical figures ($105 spend, 23/30/18 outcomes, and an 8.33% Boston rate) that don't match the $42/$58 allocations or the 10/7 planned counts. The rationale's Boston uninstall rate of 5.6% (1 of 18) also conflicts with that 8.33% metric without explanation.

## case_443: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The $140 allocation to ad_63 in scope_923 answers the question, and the cost per outcome ($4.27 vs $5.98), rejection rates (2.54% and 1.92%, both under 5%), and budget and scope caps all match the metrics and evidence. One minor gap: ad_64's $986.15 spend, identical to ad_63's, has no separate delivery citation, but the decision would only change if ad_64's spend were about $705 or less.

## case_444: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The allocations stay within the $60 and $35 scope caps and the $120 budget, the per-outcome and failure-rate figures match the cited counts and spend, and both funded ads meet the 10% limit. The one loose point is that both scope_925 variants show the same $562.73 spend and the delivery records are dated 2026-02-06, but neither changes the decision.

## case_446: review

- evidence: 4/4 checks pass
- reasoning: 4/4 checks pass
- decision: 5/5 checks pass
- judge: concern: The test runs in scope_323, which already has a $51 rollout allocation to ad_102 and an $86 max_spend_usd cap. Adding the $54 test budget brings Los Angeles spend to $105, which exceeds the cap, and the plan does not address this. The decision-metric, cancellation and rollout-sizing arithmetic otherwise checks out.

## case_447: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale says the ineligible scopes had 'lower or similar costs per outcome,' but the cited evidence gives $3.82 for ad_01 in scope_929 and $4.23 for ad_05 in scope_931, both higher than the $3.09 in scope_930. The allocation still follows from eligibility, but the stated cost comparison contradicts the plan's own numbers.

## case_448: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers both questions: the delivery_2255 benchmark is rejected because it sits in an ineligible scope and has only clicks, and the full $130 goes to ad_97 in the only eligible scope. The cited figures check out (ad_97 $822.9/140 = $5.88 with 40/470 = 8.51% uninstalls; ad_98 $822.9/100 = $8.23), and the decision respects the budget, the scope cap, and the uninstall limit.

## case_449: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The question frames the California size-message change as one that may not be allowed to ship, but the plan funds ad_173, which contains that sentence, because no record of a binding rule was found. It never states what goes live if the change is blocked, so the decision does not address the case the question raises. The numbers and the isolated-caption attribution check out.

## case_450: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The $160 goes to the only eligible scope with a cap, ad_128 in scope_933, which has the lowest confirmed cost per outcome ($4.99) and passes the 10% substitution limit, and the figures match the cited reports. Minor issues: the rationale calls scope_933 'desktop' though the scope table says 'web', and the claims about placed orders and unpublished limits have no cited evidence.

## case_451: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale says ad_51 yields about $3.18 of net value per ad dollar, but the decision metrics give $1,568.88 net value on $719.12 spend, or about $2.18 per dollar; $3.18 is the gross $26/$8.17 ratio. The other figures (88 outcomes, $8.17 per outcome, 24/488 and 24/416 late-delivery rates, the $125 allocation, and the scope_1295 exclusion) match the metrics.

## case_452: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the funding, keep-visible, and location-error questions, and its rationale matches the decision metrics: ad_72 at $5.09 per outcome with an 8.0% invalid rate under the 10% limit, and ad_71 failing placement wording. The identical spend and outcome figures for ad_71 and ad_72 are unexplained, but the choice of ad_72 rests on eligibility and creative requirements rather than on that cost tie.

## case_453: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question by allocating the full $130 to ad_98 in eligible scope_558, the only creative there that meets the 10% uninstall limit. The cited counts reproduce the stated values (ad_97 $3.89 and 11.0%, ad_98 $5.10 and 8.0%, scope_559 ineligible), and the rationale is consistent with the metrics.

## case_454: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan never addresses the request's instruction to count one verified trade-in estimate for an eligible model and condition, so one part of the requested output is missing. The allocation, metrics, timestamps, and creative citations are otherwise consistent and sound.

## case_455: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan treats ad_217's Telugu copy as the served creative, but its only dated delivery evidence (delivery_2266) is from 2026-04-02, eight months before the 2026-11-19 cutoff, and ad-limit_922 requires checking the media as served. The plan never confirms the delivered message or reconciles the stale date, and it does not address crediting a single paid, delivered, eligible first order.

## case_456: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan credits specific creative elements without an isolating test: it says viewers 'respond most once the Quick Share screen appears' from overlapping segment CTA rates (the 9147-10789 ms segment already contains the 10.0 s label), and it says arm_02's advantage 'came from footage that never shows the Quick Share screen' even though the test changed the whole window and the plan admits it cannot isolate any element. The follow-up also fixes an audience detail ('25-34') that appears neither in the scopes table nor in the cited evidence.

## case_457: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan credits the gap to the opening line by stating that arm_01 (delivery_617) shared the same delivery dates and market as arm_02, but the evidence pack has no record of delivery_617's date or spend, so that controlled-comparison claim is unsupported. The plan also tells the team to book the 76% crop while admitting it cannot confirm the address falls outside that crop.

## case_458: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question, and its numbers check out: $728.28 / 98 ≈ $7.43 and $728.28 / 161 ≈ $4.52 per outcome, net values of $1,819.72 and $3,457.72 at $26 per outcome, and late-delivery rates of 43/602 = 7.14% and 48/678 = 7.08%, both under 8%. The $125 allocation stays within the scope_169 cap, the opening-line credit matches the isolated variable, and the plan matches the baseline.

## case_459: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan correctly concludes that no opening-copy test can read out by February 25: the Standard slot reports February 26 and the Accelerated slot has only 13 approved users per arm against a 16 minimum. Its metrics (ad_24 at $5.29 and 4.65%, ad_25 at $7.40 and 6.38%) match the cited reports, the $110 allocation respects the cap, and the $30 remainder is kept unallocated consistent with the rationale.

## case_460: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The question asks for paid, fulfilled orders net of returns, but the primary net_value (outcomes × $42 minus spend) never deducts returns; return rate is only used as a secondary limit check. The rationale's '$9.59 of contribution per dollar' is also gross value per dollar (42/4.38), not net contribution (about $8.58 per dollar from the $10,758.02 net value).

## case_461: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The allocation, rationale, and decision metrics agree: ad_97 at $3.69 per outcome (775.4/210) beats ad_98 at $4.85, both meet the ≤10% uninstall limit (10.0% and 8.0%), and scope_561 is correctly excluded as ineligible. The main caveat is that the only delivery evidence is dated 2026-06-23, about four months before the 2026-10-18 cutoff, which the plan doesn't acknowledge, but the request doesn't specify a reporting window, so this doesn't change the decision.

## case_462: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The $62 allocation to ad_11 respects its $62 limit and the exclusion of ad_09 follows from its $0 limit effective 2026-12-16, which precedes the 2026-12-17 as_of date. The per-unit costs ($9.04 and $5.65) and late-fulfillment rates (2.53% and 1.96%) match the cited reports, and the 6% limit is met for both.

## case_463: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The allocation follows the confirmed metrics and the caps, but the rationale says an ad_93 limit of $62 in scope_940 binds, and no evidence supports that; ad-limit_358 covers only ad_92. The ad_93 scope_940 spend of $662.3 also matches ad_92's delivery_1753 with no separate delivery record for ad_93 in that scope.

## case_464: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan calls ad_11's 92 'qualifying outcomes' a 'net fulfilled unit' count, but no cited evidence shows that canceled or returned units were deducted, which the request explicitly requires. The rationale also cites 'Garmin peer records' that appear in no provided evidence, and it labels scope_943's OS 'desktop' when the scope table says 'web'.

## case_465: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The proposed comparison holds an age band ('18-24') fixed that appears in neither the scopes table nor the cited evidence, and its test copy mentions an Android model while the test scope is iOS-only. The image and CTA details are also uncited, so the comparison design is not fully grounded even though the current allocation and metric arithmetic check out.

## case_466: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan allocates the $125 to ad_11 in the eligible scope_562, which is correct: ad_09 has more outcomes (198 vs 153) but fails the 6% late-rate limit at 7% (49/700), and ad_09 in scope_563 is ineligible. The cost-per-outcome and rate figures check out against the cited reports. The one soft spot is that the cited outcome reports say 'qualifying outcomes' without explicitly showing that canceled or returned units were deducted, though the plan treats them as net fulfilled.

## case_467: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question by allocating the full $130 to ad_13 in scope_945, and its cost-per-outcome figures ($6.32 vs $9.23), uninstall rates (7.41% and 6.45%), and the $65 Boston limit all match the cited reports. The only loose end is the passing mention of Dunkin' ad_17, which is not in the cited evidence, but it does not affect the decision.

## case_468: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan's ranking depends on cost per retained order computed from historical spend, but ad_124's reported spend ($804.1) is identical to ad_123's, and the plan does not flag this possible copy error or state the outcome window used. The rationale's arithmetic is consistent with the reported figures, but the $155 allocation rests on unverified historical cost assumptions.

## case_469: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan correctly rejects delivery_2278 as a benchmark because it comes from ineligible scope_1308 and has no qualifying outcomes or invalid-estimate rate. It funds ad_37 in the only eligible scope, scope_1309, within the $155 cap. The cited figures check out: $796.6/150 = $5.31, $796.6/110 = $7.24, and 20/370 = 5.41% and 28/476 = 5.88% both meet the 8% limit.

## case_470: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The projections and the decision check out: 19 and 14 orders, net values of −$35.25 and −$44.00, both within the 8% limit, and scope_565 correctly excluded. But the plan never states that outcomes were credited as one paid, fulfilled, featured tiramisu drink per order ID, so it does not show that the 144 and 108 qualifying outcomes and the signed contributions match the success event.

## case_471: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The figures reconcile (981.6/184 = $5.33, 981.6/112 = $8.76, 64/696 = 9.20%, 72/824 = 8.74%), the ad_153 decision follows from the lower cost per retained order under the 10% limit, and the creative credit is tied to the quoted opening line in a test that isolated it. The rationale's reference to a "$460 brief" does not appear in the request or evidence and should be removed, but it does not change the decision.

## case_472: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale labels its per-dollar figures as net contribution (about 8.6 in scope_949 and 5.0 in scope_950), but these are gross value per dollar. Net value divided by spend from the decision metrics gives about 7.6 and 4.0. The ranking and allocation still hold, but the stated numbers disagree with the plan's own decision metrics.

## case_473: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan allocates $77 to ad_38, which meets the 8% invalid-estimate limit and matches its $77 ad limit, and it correctly excludes ad_37 because ad-limit_371 sets its capacity to $0. The per-outcome costs and invalid rates recompute correctly from the cited spend and count figures, and the baseline matches the plan.

## case_474: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The arithmetic checks out (net values of $3,725.68 and $6,749.68, return rates of 6.61% and 7.53%, both within the 8% limit), the opening-line credit is backed by an isolating test, and the allocation fits the $155 budget and scope cap. One caveat: the net-value figures come from the $642.32 historical spend, not the $155 being allocated, so they should not be read as expected returns on the new budget.

## case_477: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The projections (ad_12 ≈ 18.3 vs ad_13 ≈ 12.2), uninstall rates (7.14% and 7.89%, both ≤10%), $116 block within the $130 budget, and Vancouver exclusion all match the cited evidence and the decision metrics, and the baseline override is justified by the at-most-one and indivisible-block rules.

## case_479: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question (apply the edit in California), its numbers reconcile with the comparison and the cited reports ($10.28 vs $5.87 per order, 9.32% vs 8.74% return rate, both under 10%), it credits the opening line only because it was the sole varied element, and the $150 allocation respects the scope cap and the budget.

## case_480: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan ranks ads on cost per 'qualifying outcome' without showing that those outcomes equal the requested first confirmed two-channel cross-post. Its only dated spend source, delivery_1773, is from 2025-07-31, and the report dates are not given against the 2026-04-08 cutoff, so the freshness of the $5.17 and $7.55 figures is unverified.

## case_481: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The cited delivery record for ad_107 is dated 2026-04-30, well before the 2026-10-25 cutoff, and the outcome and secondary reports give no date windows, so the plan does not show that the 76 outcomes and 7/350 misrouting figures fall within the as-of window. The ad_107 2.0% misrouting rate also sits exactly at the limit with no margin, which the rationale does not flag as fragile.

## case_482: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question: it commits $67 to ad_101 (48 outcomes at $11.25, 5.94% cancellation, within the $67 ad-limit cap) and recommends the ad_102 follow-up test, which the account note permits because the signed settled count is zero. The rationale, decision metrics and cited reports agree, and the creative change is framed as a hypothesis with a clear decision rule.

## case_483: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale calls ad_67's 180 outcomes 'fulfilled orders' and marks the cost metric 'confirmed', but the cited outcome-report_4787 only says 'qualifying outcomes', and the plan never shows that these are fulfilled featured multipack orders counted once each, as the request specifies.

## case_484: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The cost-per-outcome figures assume $796.86 is scope-specific spend, but the same amount appears for ad_63 in both scope_957 and scope_958, and delivery_1775 reports $796.86 as ad_63's total spend on 2026-08-31. If that figure is the ad-wide total, the scope_957 cost of $5.21 is wrong, and the plan does not reconcile the spend figures before choosing scope_957 over scope_959.

## case_485: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The allocation, cost-per-outcome figures ($4.80 vs $6.00), failed-delivery rates (4.08% and 6.12%) and the ineligibility of scope_1314 and scope_1316 all match the cited evidence, and the $120 budget and 8% limit are respected. Minor gap: the rationale cites a different date for the $3.77 benchmark, which no evidence supports, though the ineligible scope and OS already justify rejecting it.

## case_486: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The numbers, the 5% limit checks, the $140 cap and the ineligible scope_184 exclusion all match the metrics. However, the rationale calls the test 'randomized,' but no cited evidence describes how arms were assigned, so this design claim is unsupported.

## case_487: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan's numbers check out: ad_05 is 11 outcomes on $89.35 (about $8.12 each) with a 9.88% rejection rate under the 12% limit, and ad_01 is correctly held as pending. The $60 allocation follows the approved ad-limit_114 ceiling, and the baseline matches.

## case_488: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan treats the $155 ad_75 cap as available new spend, but the cited delivery shows ad_75 already spent $283.92, which exceeds that cap. The rationale never explains whether the limit is incremental headroom or a total cap, which is central to the 'additional spend' question. It also doesn't confirm that the 88 qualifying outcomes apply the featured-trim and one-per-business counting rule.

## case_490: review

- evidence: 4/4 checks pass
- reasoning: 4/4 checks pass
- decision: 5/5 checks pass
- judge: concern: The creative recommendation says ad_75 'has the weaker booking-to-attendance pattern', but the cited no-show data shows the opposite: ad_75 had 8 no-shows of 50 bookings (16%) versus ad_76's 12 of 58 (20.69%). That misstated claim is part of the case for the booking-cue change, so the rationale is not reliable as written.

## case_491: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The question explicitly requires counting each eligible organization once when its first campaign is verified, but the plan never addresses this and reports qualifying outcomes (e.g., 182 for ad_132 in scope_964) with no statement that they are deduplicated by organization. The numbers otherwise reconcile with the decision metrics, scope eligibility and the 10% limit.

## case_492: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan excludes ad_123, which has better net value ($10,648.68 vs $7,624.68) and a lower return rate, based on ad-limit_387 and its zero-capacity status, but neither ad-limit_387 nor the 2026-06-17 effective date of ad-limit_389 appears in evidence_refs. The key exclusion therefore rests on an uncited limit, so it should be verified before the $77 allocation is treated as final.

## case_494: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan's allocation, cost figures ($3.74 vs $4.67 per unit), late-rate checks and scope_1319 exclusion are consistent with the cited evidence. However, the rationale's "ad_09 already sits at about 3.35%" engagement figure appears in no cited source (delivery_2287 gives 2,992 clicks on 106,192 impressions, about 2.8%), and the creative critique of ad_09's image (no price, button or urgency, unreadable fine print) is not tied to any cited image detail.

## case_495: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The allocation, metrics, caps and decision rule all check out, but the rationale says ad_131 and ad_132 differ in image and CTA, and no cited evidence supports that. The confounding conclusion still holds on the cited copy and state differences, so this is a sourcing gap rather than a decision error.

## case_497: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question with the eligible scope and the $145 allocation, and its figures check out ($680.48/152 = $4.48, 80/800 = 10.0% meets the <=10% limit, and ad_114 is 8.0% at $6.08). It respects the eligibility flag, the budget, and the baseline, and the ineligible scope_582 is correctly excluded.

## case_498: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question by funding only $72 of the $145 because the current ad limit caps ad_68 there, and it leaves $73 unallocated with that reason stated. The 13 outcomes, $8.60 cost per outcome, 5.41% and 6.25% cancellation rates, and ad_67's pending status all match the decision metrics and cited reports.

## case_499: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The $160 allocation to ad_41 in scope_970 matches the budget, scope cap, and ad cap, and the cost ($4.44), return rate (7.94%), and ad_42 comparison ($6.22, 4.88%) all recompute correctly from the cited outcome and secondary reports. Minor issues: the rationale mentions an ad_44 Pixel peer that appears in no cited evidence, and the outcome evidence predates the 2026-03-25 cutoff without a stated freshness check.

## case_500: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The allocations total the $130 shared cap, match the 2026-11-10 ad limits, respect the scope caps, and stay under the 12% failure-rate limit, and the cost-per-outcome and failure-rate figures recompute correctly from the cited spend, outcomes and counts. The proposed same-scope cue test with a decision rule answers the second part of the question.

## case_501: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan calls the test a single delivery day (2026-08-30), but both secondary rejection-rate reports cover "3 days" while the spend and outcome figures are cited without a matching window, so the metric periods do not agree. The plan also cites a delivery record only for ad_164, leaving ad_63's same-day run unsupported.

## case_502: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers both parts of the question. The $120 allocation to ad_01 in scope_1321 is the only eligible option, and it stays within the budget and scope cap. The per-outcome costs and rejection rates recompute correctly from the cited counts and both meet the 12% limit. One minor unsupported detail is the claim that the scope_1322 benchmark is from an earlier date, since no cited evidence gives its date, but this does not change the decision.

## case_503: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers both parts of the question: it says the single-edit credit cannot be claimed because the test changed two edits, and that repeating it needs a separate test since the only other scope is ineligible. The cited figures (48/$324.68 = $6.76, 104/$324.68 = $3.12, 33/309 = 10.68%, 44/384 = 11.46%) match the decision metrics, and ad_186 is correctly chosen as the lowest-cost option within the 12% limit.

## case_505: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question with ad_117 in California at $75 and ad_118 in Florida at $35, and the rationale's per-order costs and return rates match the decision metrics and cited reports (e.g., 587.07/162 = $3.62, 17/255 = 6.67%). It correctly attributes the deck's 162 orders to ad_117, respects both scope caps and the 10% return limit, and matches the baseline.

## case_507: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The $155 goes to ad_37 in scope_586, which is the only eligible scope, and the figures check out: $5.47 cost per outcome (1142.24/209), 8.0% invalid rate (88/1100) within the ≤8% limit, and ad_38 costing more at $7.42. The plan matches its baseline and states that the 8.0% result sits exactly on the limit, so any measurement rounding that pushed it above 8% would change the decision.

## case_510: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The $120 goes to ad_132 in eligible scope_590, the only cheaper-than-cap option that meets the 10% limit. The cost-per-outcome figures ($4.54, $6.05), failure rates (11%, 8%), and scope_591 exclusion all reconcile with the cited reports and the decision metrics. The plan does not explicitly confirm the once-per-organization counting rule, but the outcome counts are labeled as qualifying outcomes and nothing in the evidence contradicts that.

## case_512: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers which version, where, and how much; its cost-per-outcome figures ($5.51, $8.51, $12.43) match the spend and outcome counts; both ads meet the 6% late-fulfillment limit; and the $97 allocation sits within the scope caps and the $125 budget, with the $28 remainder left unallocated.

## case_513: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The core decision (ad_101 is the matching image, fails the 8% limit at 31/348 = 8.91%, and nothing is reserved) is consistent with the metrics. However, the creative rationale credits the ①/② numbering with helping viewers tell the cups apart, and no test isolated that element, so the claim is unsupported.

## case_514: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The ad_93 cost basis may be stale: its $811.25 spend is identical to ad_92's and matches delivery_1813, which is a 2025-10-18 record, a year before the 2026-09-24 cutoff. The plan does not confirm that the outcome and secondary reports cover the required window, so the $6.15 cost and 7.64% return rate are not clearly valid for the retained-orders question.

## case_515: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The question asks whether showing the correct parlour name first reduces location errors, but the proposed comparison's switch rule uses only invalid_campaign_code_rate and cost, and no metric measures location errors. The rationale admits this is an indirect read, yet the plan still recommends the test as answering the question instead of saying it cannot.

## case_516: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan calls the 170 ad_11 outcomes "confirmed net units" with cancels and returns deducted, but the cited outcome-report_4829 only says "qualifying outcomes" and shows no deduction. The identical 170 outcomes and $721.8 spend for ad_09 and ad_11 are also unexplained, so the net-fulfilled primary metric that drives the choice is not verified.

## case_517: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale and primary metric describe ad_33's $3.66 as cost per retained eligible order, but decision_metrics_json reports cost per qualifying outcome from outcome-report_4833, and nothing cited shows those outcomes were net of returns. The allocation likely still holds, since returns are about 6% and the ranking would not flip, but the success-event label is unsupported.

## case_518: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale's projected net values ($70.95 for ad_127, $50.60 for ad_128, after floored outcomes, the per-order incentive and the $160 reservation) do not match the decision_metrics primary values ($396.76 and $309.26), which use full spend and omit the incentive and projection. Those metrics are also labeled 'confirmed' even though they are projections. The ranking and the ad_127 choice are unchanged, but the reported numbers disagree.

## case_519: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: All three ad-scope rows report the same spend of $376.56, and delivery_1814 ties that figure to ad_24's total on one day, so the per-scope cost-per-outcome figures that drive the scope_984 pick may not reflect actual per-scope spend. The rationale does not flag or explain this.

## case_520: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan books the single $123 ad_13 block, which fits the $130 budget and projects 13 outcomes versus 8 for the $60 ad_12 block. Both uninstall rates are within the 10% limit, and the rationale, decision metrics and eligibility (scope_597 excluded) all agree.

## case_521: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan treats the report's 'qualifying outcomes' as attended eligible featured-trim test drives, counted once per business, but cites no evidence for that definition, and it never addresses the featured trim. Also, ad_75's no-show rate sits exactly at the 18.0% limit, which the plan calls confirmed without flagging the boundary risk.

## case_522: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question (only $62 can be committed, not $125), funds only ad_93, which has 10 confirmed outcomes and a 7.69% return rate under the 10% limit, and holds ad_92 back because its primary outcome is pending. The rationale's figures match the decision metrics and evidence, and the $62 allocation respects the ad limit and budget.

## case_523: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale says both live ads already mention PIN-code delivery, and the comparison quotes the current wording 'Check delivery to your PIN code', but neither claim is tied to a cited copy line, image detail or timestamp in evidence_refs. The allocation itself ($70 + $35 = $105, within the $105 shared cap and the per-ad limits) and the metrics check out.

## case_525: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan commits $70 to ad_108, which has a confirmed $5.27 cost per outcome and 0/380 misrouting, and holds the rest because ad_107's scope_601 outcome count is pending rather than a settled zero. The $70 ad limit, the $140 scope cap, the budget, and the ineligible scope_602 are all handled consistently with the decision metrics.

## case_526: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The decision metrics reconcile with the cited reports (154/$903.87 = $5.87 and 33/561 = 5.88% for ad_97; 88 outcomes at $10.27 and 66/834 = 7.91% for ad_98; 55 at $17.46 and 22/352 = 6.25% for ad_98 in scope_991). The plan correctly reassigns the 154 deck-credited outcomes to ad_97, respects the $65 and $35 caps and the 10% uninstall limit, and matches the baseline with the $30 left unallocated for stated reasons.

## case_528: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the Colorado question, and its metrics, rationale and baseline agree: ad_174 costs $3.31 per order against $5.80 for ad_97, both pass the 10% uninstall limit, and the full $130 goes to the eligible scope. Minor issues remain: the ad_98 uninstall citation (70 of 791) duplicates ad_174's figure, and the claimed control impressions (41,084) are not in the cited evidence, but neither changes the decision.

## case_529: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the funding question within both scope caps and the $125 budget, and its cost-per-outcome, return-rate and outcome figures reconcile with the decision metrics and cited reports. Ad_93 is the cheapest confirmed option in scope_994 and the only ad with data in scope_995, and both return rates meet the 10% limit.

## case_531: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The comparison says the uplift "can be credited" to the opening caption line, which overstates one unreplicated test with no significance check, and it contradicts the plan's own advice to say only "associated with." The plan also never flags that the only delivery is dated 2026-01-02, about ten months before the 2026-10-24 cutoff, and the rationale's claim that ad_108 uses different media and copy has no cited evidence.

## case_532: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the lead-product question with the requested per-dollar contribution math (ad_11 about $3.81 vs ad_09 about $3.42), and the decision metrics, rationale and allocation agree: ad_11 gets the full $125, both ads meet the 6% limit, and the net_value figures reconcile to the signed $25 and $18 terms.

## case_533: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan labels the qualifying_outcomes cost per outcome and the 7-day secondary return rate as confirmed, but nothing shows they match the requested success event: one paid, fulfilled order per eligible household, kept through the return window. The return window is never stated, so the 10% limit and the $4.63 comparison baseline may not be measured on the intended definition.

## case_534: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers both questions: delivery_2308 is rejected as a benchmark because it is in ineligible scope_1330 and has no verified outcome, and the full $120 goes to ad_131 in eligible scope_1331. The cited numbers check out (678.9/90 ≈ $7.54, 678.9/70 ≈ $9.70, 20/240 = 8.33%, 20/260 = 7.69%), both ads meet the 10% limit, and the baseline matches. The plan does not explicitly state the once-per-organization counting rule, but the outcome metrics are marked confirmed.

## case_535: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the $140 allocation question, and its figures match the decision metrics: ad_63 is $4.72 per outcome on 21 outcomes with a 2.31% rejection rate, and ad_64 is $8.26 on 12 outcomes at 2.0%. Both pass the 5% limit, ad_63 clears the 10-outcome minimum, and the allocation stays within the $140 scope cap. The one muddled point is that ad_64 is said to get nothing because of its $70 cap, when the real reason is its higher cost per outcome.

## case_536: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The proposed copy A/B test on ad_204 has no funded budget or timing. The full $140 cap is already allocated to the go-live run with nothing unallocated, and the plan gives no sample size, settlement window, or check against the 2026-10-26 decision deadline, so the test cannot be run within the request's budget as written.

## case_537: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question with ad_55 in both eligible scopes at $65 and $35, within the scope caps and the $130 budget. The recomputed cost-per-outcome and no-show figures match the cited reports, and all of them meet the 20% limit.

## case_538: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The $135 allocation to ad_23 in scope_999 fits both the scope cap and the request budget. Its $3.18 cost per claim is the lowest fundable figure, and its 3.51% rejected-area rate is under the 8% limit. The rationale's figures match the decision metrics and evidence, and the scope-level breakdown explanation is correct.

## case_539: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The numbers, the NYC-only claim, and the Chicago gating all check out against the cited evidence. However, the comparison finding describes the claim scope as including a "35-54" age band, which appears in neither the scopes table nor the cited evidence, so that scope detail is unsupported.

## case_541: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan says outcomes cannot be cleanly credited to first verified results for either arm because of the unjoinable retry roster, yet it treats ad_139's 65 outcomes at $6.55 as confirmed and uses them to fund the full $130. The rationale should either show that the ad_139 outcome report excludes the contaminated replay accounts or flag the allocation as provisional.

## case_542: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The $140 goes to ad_108 in the only eligible scope, scope_606. Its $5.15 cost per outcome (432.54/84) and 0% misrouting (0/405) meet the 2% limit, and ad_107's 3.0% misrouting (9/300) correctly fails it. The cited figures match the decision metrics, and the ineligible scope_607 result is excluded.

## case_543: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan treats the outcome and spend figures as confirmed for the 2026-11-20 cutoff, but the only dated spend record (delivery_1841) is a single day in April 2026, and the outcome reports have no date window. The $761.2 spend also appears identically across four ad-scope rows, which could indicate a data artifact that the plan does not check before relying on the $5.01 vs $8.65 cost-per-outcome gap.

## case_544: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The $150 allocation to ad_117 answers the question, and its cost per outcome ($4.69 vs $6.57) and return rate (7.41%, under the 10% limit) match the cited reports. The rationale's claim that the Anker ads are ineligible has no cited source, but it does not change the allocation.

## case_545: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question by committing $65 to ad_98, which has 11 confirmed outcomes (matching 118.68/11 ≈ $10.79) and a 7.95% uninstall rate under the 10% limit. It correctly holds ad_97 back because its outcome result is pending past the 2026-10-18 deadline, and the $65 ceiling is backed by ad-limit_119.

## case_546: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The $35 Houston allocation for ad_29 cites no ad limit or placement approval; only the DFW scope has one (ad-limit_423), so the Houston spend is not shown to clear the ad-level constraint. The delivery evidence is also dated 2025-05-15, about ten months before the 2026-03-12 cutoff, and the plan treats it as current without comment.

## case_547: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The question asks for paid, fulfilled orders after returns, but the primary net_value (for example, 208×$42 − $673.28 = $8,062.72) appears to ignore returns, and the plan never shows a returns-adjusted figure. The rationale's claim that scope_1010 would change the decision is also inconsistent with the numbers, since ad_123 there costs $3.83 per outcome versus $3.24 for the chosen cell.

## case_548: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The primary comparison ($3.55 vs $5.32) assumes ad_113 and ad_114 each spent exactly $638.8 in scope_609, and ad_113 also shows $638.8 in scope_610, but the plan never checks whether this identical spend is a data error. The rationale's claim that the ads 'differ only in copy' is also uncited, though the plan correctly declines to credit a specific element.

## case_550: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan labels the 91 and 154 counts as net fulfilled, but the cited outcome reports only say "qualifying outcomes" and nothing cites a cancellation or return deduction. The rationale also says the decision would change if "later settled reports show returns," which implies returns are not yet settled and the net count is not confirmed.

## case_551: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question by allocating the full $125 to ad_136 in the only eligible scope, the only ad that meets the 12% failure limit. The cost per outcome ($6.03 for ad_136, $4.66 for ad_135), the failure rates (10% and 13%), and the scope_614 exclusion all match the cited evidence and the baseline.

## case_552: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The allocations stay within the scope caps and the $140 budget, the cost-per-outcome and rejection-rate figures recompute correctly from the cited reports, and the deck's 210-outcome credit is correctly reassigned to ad_63. The $35 left unallocated is justified because no delivery results support spending it in either approved scope.

## case_553: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question, and its decision metrics check out: $386.16/84 = $4.60 and $386.16/64 = $6.03 for cost per outcome, and 45/375 = 12.0% (meets <=12%) and 39/390 = 10.0% for failure rate. The full $130 goes to the only eligible scope, within its cap, and the plan matches the baseline. The cited delivery date (2026-09-25) predates the 2026-11-15 cutoff and the plan doesn't state its reporting window, but this doesn't change the decision.

## case_554: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The ranking depends on spend, but every ad-scope row (ad_113 and ad_114 in scope_617, and ad_113 in scope_618) reports the identical $689.76, and only ad_114's delivery record is cited. That identical figure is unverified and could be a join or data error, which would change the $4.79 versus $7.18 comparison. The plan should confirm spend per variant before allocating.

## case_555: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question by funding $70 to ad_64, which has 12 confirmed outcomes (above the 10-outcome minimum), a $9.24 cost per outcome, and a 2.0% rejection rate within the 5% limit. The stated $70 ceiling matches ad-limit_120, the metrics recompute correctly from the cited reports, and ad_63 is correctly held back because its primary result is pending past the decision deadline.

## case_556: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The allocations and per-outcome math match the decision metrics, but the plan cites delivery records dated 2025-05-18, about ten months before the 2026-03-12 cutoff, without flagging them as stale. It also reports identical $369.32 spend for both ad_28 and ad_29 in scope_1015 without explanation, which could indicate a data error behind the funding choice.

## case_557: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale says ad_51 gives about $4.60 of net contribution per dollar, but the decision metrics imply $3.60 (net value $4,232.93 on $1,175.07 spend); $4.60 is the gross $26 value per dollar. The plan also cites identical $1,175.07 spend for both ad_50 and ad_51 without checking whether that is a data error.

## case_559: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The $62 allocation to ad_51 respects the $62 approved ceiling, the 11-outcome minimum (13 confirmed), and the 8% late-delivery limit (5.68%). The $222.94 net value, pending status of ad_50 past the decision deadline, and $63 unallocated all match the decision metrics and baseline.

## case_561: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question: the edit cannot be applied yet because ad_166's cancellation rate settles 2026-12-23, after the 2026-12-22 deadline. The per-ad cost figures (6.54 and 3.98), the 7.29% cancellation rate, and the full $145 allocation to the eligible, confirmed ad_67 all match the decision metrics and cited evidence.

## case_562: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The $130 allocation to ad_54 in scope_623 matches the decision metrics: $4.27 per outcome beats ad_55's $5.80, and its 20.0% no-show rate (78/390) meets the <=20% limit. Scope_624 is correctly excluded as ineligible. The plan does not explicitly confirm that outcomes were deduplicated to one demo per company, as the request specified, but the numbers are internally consistent.

## case_565: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question, and its CPO figures ($11.20 vs $5.60), pooled ad_184 counts (110 publications on $615.90), failure rates (8.89% and 8.77%, both within the 10% limit) and the Texas-only allocation of $120 all match the cited evidence and the scope caps. The one soft spot is that crediting the lift to the added sentence rests on a single arm comparison with no significance test, though the held-fixed design supports the attribution.

## case_567: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The metrics, limits and budget are handled correctly, but ad-limit_443 makes the $155 cap conditional on updated operations approval before the price list changes, and the rationale neither confirms that approval nor mentions the condition.

## case_568: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan commits the full $125 to ad_09, the only option with a proven 21 confirmed outcomes, which is the highest count and clears the 10-outcome minimum. Its 2.96% late-fulfillment rate meets the 6% limit, and the per-outcome costs and rates match the cited spend and report figures.

## case_569: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question with ad_51 leading. Its arithmetic checks out: net_value (260×$18 and 208×$25, less $921.05 spend), cost per outcome, the per-dollar contribution comparison, and the secondary rates (36/840 ≈ 4.29%, 39/806 ≈ 4.84%) all match, and both ads meet the 8% limit with the full $125 allocated within the scope cap. The only soft point is that both ads show identical $921.05 spend, which the plan should confirm, but it does not change the conclusion.

## case_570: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan funds the caption-only ad_12 with the full $130 scope cap, and its metrics match the cited figures: $7.04 per outcome for both ads, 6.52% versus 7.84% uninstall, and both within the 10% limit. The wording change is tied to a cited on-screen timestamp and is labeled directional, not isolated. One minor gap: it never explicitly confirms that the qualifying outcomes are first fulfilled paid app orders counted once per install.

## case_571: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The allocation ($67 to ad_23 in scope_628, $68 unallocated, scope_629 excluded) matches the decision metrics, the arithmetic checks out ($528/60 = $8.80; 30/495 = 6.06%; 40/670 = 5.97%), and the follow-up test is correctly gated on ad_21's zero settled count. The plan says the test does not change today's allocation and that the cause of the drop-off is unproven.

## case_572: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The decisive compliance claim that ad_132 lacks walkthrough wording relies on a quoted copy line that no evidence_refs entry cites, and the claim that the ad_131 image carries no walkthrough wording and has a headline 'Cut the bull$pend.' is likewise uncited. The metrics and the ad_131 vs ad_134 scope reasoning do check out.

## case_573: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan treats the 204 and 156 'qualifying outcomes' as verified first-published projects, but the cited outcome reports never show URL/workflow verification or one-count-per-builder deduplication, which the request requires. The cost-per-outcome figures and the 7.32% failure rate also come from different reporting windows, and the window for the outcome counts is not stated.

## case_574: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale says ad_33's $150 cap is effective 2026-05-13, but that date appears only in ad-limit_449, which is ad_34's $75 cap. The ad_33 evidence (ad-limit_447) gives no effective date, so the cap's validity as of the 2026-05-14 cutoff is unsupported.

## case_575: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question with ad_34 funded at $75 in Mumbai and $35 in Delhi NCR, within the $150 budget and the scope caps. Its cost-per-outcome figures ($3.26 vs $4.66) and return rates (8.51%, 7.55%, 7.76%) match the decision metrics and the cited reports, and it correctly treats the deck's 160 ad_33 credit as planning-only. The one caveat is that the delivery records are dated 2025-11-10, about six months before the cutoff, and the plan does not mention that recency gap.

## case_576: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question with a $67 allocation to ad_61 in scope_1032, and its CPO and failure-rate figures match the cited reports. Excluding ad_58 is justified by its $0 limit effective 2026-04-07, before the 2026-04-08 cutoff, and the plan matches the baseline. One minor gap is that ad-limit_453 is called the 'latest' limit without a date comparison to ad-limit_455.

## case_577: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question by allocating the full $125 to ad_51 in eligible scope_630, the only option that meets the 8% late-delivery limit there. The rationale's figures match the decision metrics (168 outcomes, $3,176.64 net, 72/1200 = 6.0%), and the ineligible scope_631 is correctly excluded.

## case_578: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The comparison holds 'ad copy' and 'Sign Up CTA' fixed, but the revised arm adds a new closing line and a visible Sign Up prompt, so the test varies those same elements. The plan also never assigns budget or confirms the test can settle before the 2026-10-24 decision deadline.

## case_579: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The proposed follow-up rewrites the ad copy line, but ad-limit_886 clears the delivered ad with its associated asset, caption, and CTA, so the caption change falls outside the signed package and is not shown to be cleared. The plan also never states how first successful delivery was deduplicated per person, which the question asked it to credit.

## case_580: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question by giving the full $160 to ad_82 in the only eligible scope (scope_634), which meets the 10% substitution cap at 8.0%. The rationale matches the decision metrics, the per-outcome costs recompute from the cited spend and outcome counts, and the ineligible Chicago result is correctly excluded.

## case_581: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan asserts that the festive montage 'provides' the festive get-together multipack video that placement approval requires, but the cited evidence shows only a single can pour at 00:02, and the end card shows only the Zero and Pink Edition cans, not the featured multipack. The approval claim is unsupported, and it is the basis for keeping the montage as the opening.

## case_582: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale says the ad_71 scope_1349 result comes from an 'April window' that is not comparable with May deliveries, but no cited evidence states that date (delivery_2328 is the only dated source and it is May 12). The claim is unsupported, and the exclusion of that benchmark partly rests on it.

## case_584: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question with ad_42 in California ($80) and Texas ($35), leaving $45 unused because both scope caps are reached. The reported cost-per-outcome and return-rate figures match the cited outcome and secondary reports, and the 6.25% and 7.25% rates are within the 10% limit. The only gap is that the label "Quick Share creative" for ad_42 has no cited copy line or image detail.

## case_585: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question with ad_118 funded at $75 in scope_1035 and $35 in scope_1036, and the stated figures reconcile with the reports: $838.11/234 = $3.58, $838.11/156 = $5.37, $890.50/117 = $7.61, and the return rates of 6.67%, 7.59% and 7.28% are consistent with the cited counts. The reason for not funding ad_117 is stated, and both funded placements meet the 10% return limit.

## case_586: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan books the single $139 ad_75 block in eligible scope_638, which projects 29 outcomes versus 19 for the $73 ad_76 block, and both ads meet the 18% no-show limit (15.66% and 15.31%, which match the settled 65/415 and 60/392 rates). It correctly rejects the partial-block baseline split, excludes ineligible Lyon, and stays within the $155 budget.

## case_587: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers both parts of the question: it rejects delivery_2335 as a benchmark because it sits in ineligible scope_1350 and lacks a confirmed cross-post count and failure-rate report, and it puts the full $135 into ad_58 in the only eligible scope. The cost-per-outcome values ($3.77 and $5.14), the failure rates (10.42% and 9.8%, both under the 12% limit), and the ineligible-scope exclusions all match the cited evidence. One minor gap is that the plan never confirms that 'qualifying_outcomes' equals first_confirmed_two_channel_cross_post.

## case_588: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan funds ad_218 at the $125 cap, excludes the white-shoe ad_219 and the ineligible New York scope, and its metrics match the evidence (93/$518.14 = $5.57, 69/$518.14 = $7.51, 28/399 = 7.02%, 23/322 = 7.14%). The creative edit keeps the all-black packshot, CTA, offer and destination fixed and cites the image and copy line.

## case_589: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan ignores the pending operations approval for playset SKU stock that ad-limit_461 requires before the gift-delivery promise, and its fallback to ad_51 in the Midwest conflicts with the note that availability is local and cannot be transferred. The rationale also labels gross value per dollar (5.56) as net contribution; the net figure from the decision metrics is 4.56.

## case_590: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The numbers and the ad_131 choice in scope_640 are internally consistent, but the question explicitly requires counting each eligible organization once for its first verified sandbox campaign, and the plan never confirms that deduplication was applied to the 80 and 60 outcomes it uses.

## case_591: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The funding decision (ad_124 at $77 in New York and $35 in Massachusetts, with the $43 remainder unallocated) follows from the caps and metrics, but the rationale's '5.8 per dollar' (New York) and '2.4 per dollar' (Massachusetts) are gross value ratios, not the net_value figures in decision_metrics, which imply about 4.8 and 1.4 per dollar. The rationale also names ad_124 as the QuietComfort Headphones video, which no cited evidence supports.

## case_592: review

- evidence: 4/4 checks pass
- reasoning: 4/4 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan's claim that reports arrive about six days after delivery is not in the cited evidence; the 'over 6 days' entries describe measurement windows, yet this lag is the basis for the deadline conclusion. The comparison also flags fits_budget as false although the estimated $56 fits the $57 available, so the budget flag contradicts its own numbers.

## case_593: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The cost-per-outcome figures ($3.76 and $5.91), failure rates (10.22% and 9.70%), and the ineligibility of the Android scopes all match the cited reports and the scope table, and the $130 allocation respects the scope cap and the 12% limit. The identical $248.28 spend figure across several ad and scope rows is worth confirming against the source data, but it does not contradict the plan's conclusion.

## case_595: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan funds ad_71 on the strength of metrics from its current creative, whose on-image Waluj address contradicts the Panchvati requirement, while the fix is only a pre-ship recommendation. The proposed test also uses a 3-day invalid-code window starting 2026-05-21, which cannot finish before the 2026-05-23 decision deadline, so its switch rule cannot be applied in time.

## case_596: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale picks ad_41 on its confirmed $7.28 vs $8.74 cost in scope_162, but the comparison says that same gap is not clean evidence because household overlap is unresolved and breaks the once-per-household count. The plan relies on numbers it elsewhere calls unreliable, so the booking decision is not fully supported.

## case_597: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale describes ad_11's 12 outcomes as "net fulfilled units," but the cited outcome report only says "12 qualifying outcomes," with no evidence that canceled or returned units were deducted, which the question requires. The ad_09 spend of $87.76 also matches ad_11's delivery exactly and has no cited support, though it does not change the decision.

## case_598: review

- evidence: 4/4 checks pass
- reasoning: 4/4 checks pass
- decision: 5/5 checks pass
- judge: concern: The proposed Mumbai test needs $56, but the plan's own rationale says scope_303 leaves only $46 beyond the $60 rollout, yet the comparison is still marked fits_budget: true. The plan also never states the total count of retained eligible orders the question asks for.

## case_599: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The funding choice of ad_58 in scope_1358 at $135 is supported by the cited outcome and secondary reports (581.98/105 = $5.54; 42/434 = 9.68% ≤ 12%), and the plan correctly excludes ad_59 as ineligible and ad_61 on creative. The only soft spot is that the answer on referencing the preview and publishing statuses is conditional on placement review, but the plan labels the status line as unshipped and unsupported rather than presenting it as approved.

## case_600: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale and comparison assert creative facts that no cited evidence supports: that ad_63 and ad_164 share the same image, that ad_164 'only repeats the format line', and that the current copy is 'Battle Royale format copy'. No copy line, image detail, or timestamp is cited for these, and the scopes table contains none. The allocation math and limit decisions are otherwise consistent with the reported figures.

## case_601: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale and comparison say ad_13 runs at about 2.2% and ad_12 at about 3.6% engagement, but no cited evidence supports these figures. The only ad_13 delivery citation (delivery_2345) gives 944 clicks on 57,496 impressions, about 1.6%, and it is a click rate, not the interactions-per-impression metric the 4.8% Dunkin' target uses, so the diagnostic comparison is unsupported and mixes metrics.

## case_602: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The question requires counting each eligible organization once when its first campaign is verified as published, but the plan never says whether the 110 and 70 qualifying outcomes were deduplicated by organization, so the cost-per-outcome ranking may rest on inflated counts. The arithmetic, limit checks, and the scope_1047 allocation are otherwise consistent with the cited evidence.

## case_603: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The cost-per-outcome figures ($5.06 vs $9.56), the cancellation rates (5.35% and 5.33%), the scope_1051 and scope_1052 ad_68 costs, and the ineligibility of the other scopes all match the cited evidence. The $145 allocation to ad_67 in scope_1050 respects the budget, cap and 8% limit, and the rationale matches the baseline.

## case_604: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: Both ad_71 and ad_72 report identical spend of $165.21, and the January delivery record for ad_71 shows the same figure, so the cost-per-outcome ranking may rest on a copied value. ad_72's $165.21 also exceeds scope_643's $150 cap, and the plan does not mention either issue.

## case_605: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The allocations stay within the $145 budget and both scope caps, and the rationale's cost-per-outcome and cancellation figures match the decision metrics and recomputed ratios. The plan also correctly treats the deck's 224 ad_67 credit as an unconfirmed attribution that the delivery records place on ad_68.

## case_606: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers both questions: it rejects the stronger-looking past report as a benchmark because it comes from ineligible scopes and dates, and it allocates the full $125 to the only eligible scope. Its net values ($3,359.50 and $2,319.50), per-dollar figures and late-delivery rates (4.44% and 6.52%, both within the 8% limit) all match the decision metrics and cited evidence.

## case_607: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers both parts of the question: delivery_2356 is rejected as a benchmark because it ran in ineligible scope_1366 and has only funnel events, and the full $155 goes to ad_37 in eligible scope_1367. The cited numbers reconcile ($903.21/165 = $5.47, $903.21/121 = $7.46, 22/407 = 5.41%, 33/561 = 5.88%), both ads meet the 8% invalid limit, and the allocation respects the budget and scope cap.

## case_608: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan never shows that the qualifying outcomes meet the seven-day click-to-transfer window, and the only dated spend record (delivery_1923, $771 for ad_29, dated 2025-10-10) predates the 2026-03-14 cutoff, yet the same $771 is used as the spend denominator for all four decision rows. The cost-per-outcome figures are arithmetically consistent, but their time window is unverified.

## case_609: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The $65 allocation to ad_140 is sound and matches the cited outcome and secondary figures, but the decision_metrics list ad_139 spend as $106.09, the same figure as ad_140, and no cited evidence supports it. The decision doesn't depend on that number, but the metric should be verified before the plan is relied on.

## case_610: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The rationale says the $155 allocation buys 112 retained orders at $4.63 each, but those figures come from the $518.72 historical spend on 2026-06-06, so at $155 the expected outcomes and net value would be much lower. The plan also never reconciles the 112 qualifying outcomes with the 18-of-360 return report, so it is unclear whether 112 is already net of returns.

## case_611: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The allocation of $125 to ad_135 in scope_1058 answers the question within the eligible scope and cap. The cited spend, outcome and failure-rate figures recompute correctly, all passing cells meet the 12% limit, and the rationale correctly ties the ranking to the OS breakdown and the $0 cap on scope_1059.

## case_612: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The transfer-failure figures (25/340 and 24/372) come from 3-day secondary reports, but the success event requires transfers to finish within 7 days of the click, and the plan never reconciles that gap or confirms the qualifying-outcome counts use the 7-day window. The follow-up test is also unfunded, since the full $145 is already allocated to ad_197 with $0 unallocated, and the rationale's switch condition omits the 10% failure-rate requirement.

## case_613: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers both parts of the question: it claims only the combined copy-and-CTA change, not a single edit, and proposes a split test before repeating in West Coast once scope_226 is eligible. Its cost and failure-rate figures match the decision metrics, the allocation stays within the $145 cap and the 10% limit, and the deviation from baseline is absent.

## case_614: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The allocation, cost-per-claim, and rejection-rate figures reconcile with the cited reports, and the ad_23 exclusion is supported by ad-limit_683. However, the creative recommendations credit the sign-hold beat as the 'core' and cut the closed-shutter opening based on raw CTA click counts per segment, with no isolating test, and those segments have different playback bases.

## case_617: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The primary and secondary figures rely on outcome and secondary reports with no stated date window, and the only dated delivery record (delivery_1940) ran on 2025-10-28, about 11 months before the 2026-09-24 cutoff. Both ads also show identical $642.24 spend, which suggests a possible data copy error. The plan marks these metrics as confirmed without addressing either issue, so the $125 allocation's basis for the cutoff is unverified.

## case_618: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The allocation sums to $160 within the scope and ad caps, excludes ad_45 for its 15% return rate, and the cost and return figures match the cited outcome and secondary reports. The proposed workflow-first comparison is correctly held out of today's spend, and the reviewer's remaining doubts are minor, such as three ads reporting identical $1671.74 spend.

## case_619: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan funds only ad_82, the one option with confirmed outcomes (12 at $8.91, 7.53% substitution), and correctly holds ad_81 as pending. The $80 cap comes from the cited ad-limit_127, and the $80 unallocated is explained. The plan does not say whether that $80 limit is cumulative, given ad_82 already spent $106.89 on 2026-06-20, but the rationale treats it as a new allocation, so this is a minor ambiguity.

## case_620: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan funds ad_64 in both approved scopes up to each cap, which uses the $105 available under the caps and the $70 ad limit, and it leaves $35 unallocated as the caps require. The cost-per-outcome and rejection-rate figures match the cited spend, outcome, and secondary counts, and both ads are within the 5% limit.

## case_621: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The allocation of $120 to ad_85 matches the decision metrics: 22 confirmed outcomes at $4.46 each (98.05/22), a 7.08% delivery failure rate under the 10% limit, and the lowest cost per outcome against ad_86's $7.54. The scope cap and request budget are respected, and the baseline agrees. The only loose end is the uncited Meesho peer-ad claim in the rationale, which does not affect the decision.

## case_622: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question with a $130 allocation to ad_97 in scope_1070, and its CPA ($5.21 vs $7.30), uninstall rates (6.12%, 6.45%), and budget/cap/limit reasoning all match the decision metrics and the cited evidence. One minor gap: the rationale does not confirm that the ad-limit_476 approval, which is conditional on the drop being live, still applies as of the 2026-10-15 cutoff.

## case_624: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question, its cost-per-outcome and return-rate figures match the cited reports, the $150 allocation respects the scope cap, and it correctly identifies scope as the breakdown that matters. The main residual risk is that all delivery evidence is from 2026-02-01, about five months before the 2026-07-17 cutoff, and the plan does not discuss whether that data still reflects current performance.

## case_625: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan reserves only ad_76 on the correct compliance grounds, but it never addresses the requested one-outcome-per-eligible-business count. It also reports identical spend ($376.3) and identical outcomes (60) for ad_75 and ad_76 as separately confirmed without noting that this may be a data duplication, so the 60-outcome and $6.27 figures are not verified.

## case_626: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The selection is correct: ad_81 yields +$109.10 versus +$27 for ad_82 under the requested formula, and it stays under the 10% substitution limit. However, the decision_metrics_json reports net_value of 524.0 for ad_81 and 274.4 for ad_82 on $589.6 spend, which contradicts the rationale's reservation-based figures and would mislead anyone reading the metrics.

## case_627: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The proposed callout is placed 'over the finished draft,' but the same recommendation requires the Highlights draft to stay 'fully visible and unobstructed,' so the proposed edit conflicts with the required screen. The cited '50 CTA clicks in video-segment_577' claim also has no supporting detail in evidence_refs.

## case_628: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The allocations respect the scope caps and the signed ad limits, the substitution rates match the cited counts, and ad_84 is correctly excluded for breaching the 10% limit. The proposed ZIP-order test is correctly kept out of today's spend. The only weak point is the uncited claim that the ads differ in copy and video, which does not change the allocation.

## case_629: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The $77 allocation to ad_76 in scope_1078 is capped by ad-limit_486, ad_75 is correctly excluded by its $0 limit (ad-limit_484), and the $78 remainder and per-outcome and no-show figures recompute correctly from the cited reports. The only soft spot is that the rationale calls the 64 outcomes 'attended drives' without evidence confirming the featured-trim and one-per-business counting rules.

## case_631: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The allocation ($80 to ad_97, $50 to ad_98) respects the signed ad caps, the $110 scope cap and the $130 budget. The cost-per-outcome and uninstall figures recompute from the cited spend and counts, ad_99 is correctly excluded for failing the 10% limit, and the proposed cue test is correctly kept from changing today's spend.

## case_632: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The plan never confirms that the 48 and 104 qualifying outcomes were deduplicated to one attended test drive per eligible business, as the question required. It also states the single-edit claim as supported from one 2025-08-01 delivery without any uncertainty check, and it describes ad_76's image, copy and CTA differences without citing evidence for them.

## case_634: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan commits the full $155 to ad_37, which has 19 confirmed qualifying outcomes, $4.97 cost per outcome, and a 6.19% invalid rate within the 8% limit, and these figures match the decision metrics and evidence. One minor issue: the rationale says all evidence comes from a single $94 delivery, but secondary-report_1379 covers 3 days, so that wording should be corrected.

## case_635: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The allocation of $130 to ad_139 matches the budget and scope cap, and its metrics check out: $106.94/21 = $5.09 per outcome, 10 of 95 = 10.53% failure (within the 12% limit), and 21 outcomes clears the 10-outcome minimum. The plan matches the baseline and its rationale agrees with the metrics.

## case_638: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The metrics reconcile: 115.62/16 and 115.62/27 give $7.23 and $4.28, the invalid-code rates of 9.17% and 8.41% match the report counts, and the Marathi-only credit matches the copy-only test. The plan funds ad_188 only with the signed crop, notes that the crop has no results yet, and holds spend if the address removal can't be verified.

## case_639: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan declines all spend because the only storefront image shows the Sambhajinagar address and no compliant creative is approved, which matches the production rule. The cited figures (e.g., $7.23 and $4.28 per outcome, 9.17% and 8.41% invalid codes) recompute correctly, and the plan correctly states that the test isolated only copy language.

## case_640: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: concern: The numbers reconcile and the copy-only isolation supports the translation credit, but the test ran on 2026-10-11, about six weeks before the 2026-11-20 cutoff, and the plan does not address whether that evidence is still current. The delivery-failure figures also come from a 3-day secondary report while the spend and outcomes come from the one-day delivery, so the 10% limit check uses a different window than the primary metric.

## case_641: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question, and its numbers agree with the metrics: $723.84/112 = $6.46 and $723.84/224 = $3.23, with failure rates of 72/792 = 9.09% and 80/904 = 8.85%, both within the 10% limit. It allocates the full $120 to the eligible Hyderabad Telugu ad and correctly withholds credit for the translation alone because the test also changed the CTA.

## case_642: review

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 4/5 checks pass; FAILED agent verifier accepted the model plan (ad_191/scope_1462 lacks a confirmed primary result that meets the secondary limit)
- judge: concern: The plan says ad_191 can tolerate 2 additional misroutes, but the two unresolved checkouts are already counted in the 2/100 worst case, so the true additional tolerance is 0. The decision metrics also list ad_191's secondary result as pending with a null value, while the comparison calls the analysis complete and the rationale treats the limit as met.

## case_643: pass

- evidence: 4/4 checks pass
- reasoning: 3/3 checks pass
- decision: 5/5 checks pass
- judge: pass: The plan answers the question: the Spanish option's worst case is 3/100 (3.0%), above the 2% limit, so it gets nothing today, and the full $140 goes to ad_107 (0.99%, meets limit). The best/worst rates, the one tolerable additional misroute, and the settlement trigger all match the decision metrics and the cited evidence.

