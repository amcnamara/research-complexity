import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Topology.Order.Lattice
import Mathlib.Topology.Constructions
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

/- The fixed-point principle on a finite cube is an explicit premise.
   The geometric construction of the continuous test prices is external. -/
namespace MatchingWall

open Set Finset

variable {ι : Type*} [Fintype ι]

noncomputable def cube (ι : Type*) := Icc (0 : ι → ℝ) 1

theorem atFixed {s z : ℝ} (h : max 0 (min 1 (s + z)) = s) (a : ℝ) :
    (a-s*a) * max 0 z + s*a * max 0 (-z) = 0 := by
  rcases lt_trichotomy z 0 with hn | he | hp
  · have hz : s = 0 := by
      rcases le_total (min 1 (s+z)) 0 with hm | hm
      · rw [max_eq_left hm] at h
        exact h.symm
      rw [max_eq_right hm] at h
      linarith [min_le_right (1:ℝ) (s+z)]
    simp [hz, max_eq_left hn.le]
  · simp [he]
  · have hz : s = 1 := by
      rcases le_total 1 (s+z) with hm | hm
      · simpa [min_eq_left hm] using h.symm
      rw [min_eq_right hm] at h
      linarith [le_max_right (0:ℝ) (s+z)]
    simp [hz, max_eq_left (neg_nonpos.mpr hp.le)]

/-- The contribution of all strict source comparisons is loss. The sum
    adds the contributions of the original ties at the test price. -/
theorem noEscape
    (brouwer : ∀ f : (ι → ℝ) → (ι → ℝ), ContinuousOn f (cube ι) →
      MapsTo f (cube ι) (cube ι) → ∃ s ∈ cube ι, f s = s)
    (z a : (ι → ℝ) → ι → ℝ) (loss : (ι → ℝ) → ℝ)
    (cont : ∀ i, ContinuousOn (fun s => z s i) (cube ι))
    (slack : ∀ s ∈ cube ι, 0 ≤ loss s +
      ∑ i, ((a s i-s i*a s i)*max 0 (z s i) + s i*a s i*max 0 (-z s i))) :
    ∃ s ∈ cube ι, 0 ≤ loss s := by
  let f : (ι → ℝ) → (ι → ℝ) := fun s i => max 0 (min 1 (s i + z s i))
  have cf : ContinuousOn f (cube ι) := by
    apply continuousOn_pi.mpr
    intro i
    exact continuousOn_const.sup (continuousOn_const.inf
      ((continuous_apply i).continuousOn.add (cont i)))
  have fc : MapsTo f (cube ι) (cube ι) := by
    intro s _
    constructor
    · exact fun _ => le_max_left _ _
    · exact fun _ => max_le zero_le_one (min_le_left _ _)
  obtain ⟨s, hs, fix⟩ := brouwer f cf fc
  refine ⟨s, hs, ?_⟩
  have h := slack s hs
  have ht := sum_eq_zero (s := univ) (fun i _ =>
    atFixed (z := z s i) (s := s i) (congrFun fix i) (a s i))
  rwa [ht, add_zero] at h

#print axioms MatchingWall.noEscape

end MatchingWall
