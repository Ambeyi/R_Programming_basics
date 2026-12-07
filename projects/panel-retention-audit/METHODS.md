# Methods

Each row represents one observed participant at one wave. Presence is determined by the existence of a row, irrespective of whether other survey variables are complete. Participant identifiers are stripped of surrounding whitespace and must be nonblank. Duplicate participant-wave pairs and unknown wave labels stop the analysis. Wave names must be unique nonblank strings; use the same spelling in the input and command.

The first declared wave defines the baseline cohort. Baseline coverage is the number of its participants observed at a given wave divided by the original baseline size. New entrants never enter that denominator. When baseline size is zero, the fraction is undefined and exported as a blank cell.

For each pair of consecutive declared waves, retained participants are present in both; absent-next participants are present only in the earlier wave; added participants are present only in the later wave. Retention divides retained participants by the earlier wave's count. It is undefined when that wave is empty.

First-seen participants have no observation at any earlier declared wave. Returning participants have an earlier observation but none at the immediately preceding wave. Added participants therefore include both first-seen and returning participants. The first wave has zero returning participants.

A participation pattern records 1 for presence and 0 for absence in declared wave order. Counts include only participants observed at least once; the tool cannot count people never observed. It does not infer why observations are missing, estimate response rates against an invitation list, apply survey weights or establish permanent dropout. A gap is an absence in the supplied data, not evidence of a particular participant outcome.

The supplied example is synthetic. Reports contain aggregates rather than participant identifiers; small pattern groups can still be sensitive when working with real data, so use an appropriate disclosure process before publishing real outputs.
