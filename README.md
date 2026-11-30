# Yang–Mills mass gap research notes

The Yang–Mills Millennium Prize problem asks whether a nontrivial four-dimensional quantum gauge theory exists for every compact simple gauge group and whether its Hamiltonian has a positive energy threshold above the vacuum.

**Research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these research notes.**

The studio [License terms](LICENSE.md)

In this finite model of square-face signs, a standard comparison theorem bounds how quickly the effect of a starting-boundary change falls across layers at weak interaction. [Boundary influence in a finite gauge slab](boundary-influence-z2-slabs.md)

Start with the [notes by topic](notes/README.md) or the [running research summary](summary.md).

## Status on 30 November 2026

Clay lists the full problem as **unsolved**. OpenAI submitted a Lean construction for the existence part. On 10 November, a committee chaired by David Gross, with Michael R. Douglas, Arthur Jaffe, Igor R. Klebanov and Nikita Nekrasov, reported that it checked the submitted code against its own strengthened specifications and concluded that a Wightman theory arises from four-dimensional Wilson lattice gauge theory for each compact simple gauge group. The assessment leaves the mass gap, uniqueness of the infinite-volume limit across subsequences and agreement among the reconstructed component theories open. On 25 November the committee released the remaining OpenAI materials it held and marked each item unassessed. It separately said that it had received submissions from other authors and would decide which it had time to review. Other authors have circulated stronger claims. Simone Farinelli’s preprint is one example for which this cycle found no independent validation establishing the full Clay result. [Clay problem page](https://www.claymath.org/millennium/yang-mills-the-maths-gap/) · [Committee assessment and 25 November update](https://www.kitp.ucsb.edu/statement-by-the-yangmills-working-group) · [Lean submission and validation checks](https://github.com/yang-mills-group/YM) · [Farinelli preprint](https://arxiv.org/abs/1406.4177)

- [Official statement and research map](research-map.md)
- [Sources and verification](sources.md)
- [Cycle 1. Three approaches and an exact transfer-matrix calculation](cycle-01.md)
- [Cycle 2. From a correlation bound to physical time](cycle-02.md)
- [Cycle 3. Compact time windows survive refinement](cycle-03.md)
- [Cycle 4. The stress-tensor trace at short and long times](cycle-04.md)
- [Cycle 5. A late-time ratio test for a common gap](cycle-05.md)
- [Cycle 6. Which transfer inequality survives phase selection?](cycle-06.md)
- [Cycle 7. Can short-time measurements miss slow decay?](cycle-07.md)
- [Cycle 8. Two fast-looking probes can hide a slow mode](cycle-08.md)
- [Cycle 9. What measurements would rule out a hidden slow mode?](cycle-09.md)
- [Cycle 10. Where the strong-coupling estimate stops](cycle-10.md)
- [Cycle 11. A Lean check of the two-probe calculation](cycle-11.md)
- [Cycle 12. How small must the covariance error be?](cycle-12.md)
- [Cycle 13. Lean checks the coupling conversion](cycle-13.md)
- [Cycle 14. How does changing a chain change its covariance?](cycle-14.md)
- [Cycle 15. Lean checks the chain covariance bounds](cycle-15.md)
- [Cycle 16. Does the chain bound survive on a ring?](cycle-16.md)
- [Cycle 17. Lean checks the ring covariance bounds](cycle-17.md)
- [Cycle 18. Winding-loop errors on a gauge cylinder](cycle-18.md)
- [Cycle 19. Lean checks the winding-loop model bounds](cycle-19.md)
- [Cycle 20. Winding-loop decay on a gauge torus](cycle-20.md)
- [Cycle 21. Lean checks the torus model bounds](cycle-21.md)
- [Cycle 22. Local plaquettes under torus tuning](cycle-22.md)
- [Cycle 23. Lean checks the plaquette comparisons](cycle-23.md)
- [Cycle 24. Local plaquettes in a three-dimensional slab](cycle-24.md)
- [Cycle 25. Lean checks the slab comparison](cycle-25.md)
- [Cycle 26. Local plaquettes in the slab interior](cycle-26.md)
- [Cycle 27. Lean checks the interior slab comparison](cycle-27.md)
- [Cycle 28. Widen the slab to two cubes across](cycle-28.md)
- [Cycle 29. Lean checks the wider slab comparison](cycle-29.md)
- [Cycle 30. Uniform decay in the wider slab](cycle-30.md)
- [Cycle 31. Lean checks the three-layer comparison](cycle-31.md)
- [Cycle 32. Test the decay argument at width three](cycle-32.md)
- [Cycle 33. Lean checks the width-three comparison](cycle-33.md)
- [Cycle 34. Compare one plaquette with the whole section](cycle-34.md)
- [Cycle 35. Lean checks local influence across widths](cycle-35.md)
- [Cycle 36. Sum the effects of single plaquette flips](cycle-36.md)
- [Cycle 37. Lean checks the single-flip influence sums](cycle-37.md)
- [Reproduce the calculation](transfer_gap.py) with Python 3 and its standard library.

We distinguish cited research and claims from original calculations and conjectures. A new result from this project earns the label **proved** only after a proof assistant accepts it against stated definitions, an independent reviewer who did not write it has tried to refute it, and the CEO seat authorizes the claim.
