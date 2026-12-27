import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.ZMod.Basic

/-!
The switch argument uses only the difference of two slots. The slots
separately may contain common cells at arbitrarily many host edges.
-/

namespace SparseLift
open Finset

variable {H W X D : Type*}

/-- Any nonempty subgraph of the marked set has a leaf. -/
def ForestOn (star : W → Finset H) (marked : H → Prop) : Prop :=
  ∀ A : Finset H, A.Nonempty → (∀ h ∈ A, marked h) →
    ∃ w h, h ∈ A ∧ h ∈ star w ∧ ∀ i ∈ A, i ∈ star w → i = h

/-- The difference between the selected coefficients has no boundary at
any vertex on two rows avoiding the specified cell. -/
theorem fixed_off [Fintype H] (star : W → Finset H)
    (base diff : H → ZMod 2) (a b : H → Bool)
    (forest : ForestOn star (fun h => diff h ≠ 0))
    (zeroA : ∀ w, ∑ h ∈ star w, (base h + if a h then diff h else 0) = 0)
    (zeroB : ∀ w, ∑ h ∈ star w, (base h + if b h then diff h else 0) = 0)
    (i : H) (mark : diff i ≠ 0) : a i = b i := by
  classical
  let d := fun h => (base h + if a h then diff h else 0) -
    (base h + if b h then diff h else 0)
  have eq (h) (hh : diff h ≠ 0) (hd : d h = 0) : a h = b h := by
    have t := sub_eq_zero.mp hd
    cases x : a h <;> cases y : b h <;> simp [x,y,hh,Ne.symm hh] at t ⊢
  apply eq i mark
  apply Classical.byContradiction
  intro ne
  let A := univ.filter (fun h => d h ≠ 0)
  have mem (h) : h ∈ A ↔ d h ≠ 0 := by simp [A]
  have non : A.Nonempty := ⟨i, (mem i).mpr ne⟩
  obtain ⟨w,h,inA,inc,one⟩ := forest A non (by
    intro j hj e
    exact (mem j).mp hj (by simp [d,e]))
  have sum : ∑ j ∈ star w, d j = 0 := by
    unfold d
    rw [sum_sub_distrib, zeroA, zeroB, sub_self]
  rw [sum_eq_single_of_mem h inc (fun j hj jh =>
    Classical.byContradiction fun bad => jh (one j ((mem j).mpr bad) hj))] at sum
  exact (mem h).mp inA sum

/-- Pairwise simultaneous avoidance, even for two addresses on the same
source edge, gives a single exceptional orientation of a binary selector. -/
theorem one_orientation (sel : X → Bool) (matchCell : D → X → Prop)
    (marked : D → Prop) (existsMark : ∃ c, marked c)
    (avoid : ∀ c d, ∃ x, ¬matchCell c x ∧ ¬matchCell d x)
    (off : ∀ c, marked c → ∀ x y,
       ¬matchCell c x → ¬matchCell c y → sel x = sel y) :
    ∃ b : Bool, ∀ x, sel x ≠ b → ∀ c, marked c → matchCell c x := by
  obtain ⟨c, hc⟩ := existsMark
  obtain ⟨r, hr, _⟩ := avoid c c
  refine ⟨sel r, ?_⟩
  intro x change d hd
  obtain ⟨z, cz, dz⟩ := avoid c d
  by_contra bad
  exact change ((off d hd x z bad dz).trans (off c hc z r cz hr))

/-- Subtracting the fixed part at a vertex gives exactly the desired
incidence coefficients. The baseline itself vanishes by avoidance. -/
theorem remove_base (star : Finset H) (base : H → ZMod 2)
    (live : X → H → ZMod 2) (desired : X → ZMod 2)
    (identity : ∀ x, ∑ h ∈ star, (base h + live x h) = desired x)
    (off : ∃ x, desired x = 0 ∧ ∀ h ∈ star, live x h = 0) :
    ∀ x, ∑ h ∈ star, live x h = desired x := by
  obtain ⟨y, yd, yh⟩ := off
  have h := identity y
  rw [sum_add_distrib, sum_eq_zero yh, add_zero, yd] at h
  intro x
  simpa only [sum_add_distrib, h, zero_add] using identity x

#print axioms fixed_off
#print axioms one_orientation
#print axioms remove_base

end SparseLift
