import Mathlib.Algebra.BigOperators.Ring.List
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace ParityReadoutCheck

/-- Weighted joint transforms for parity-zero and parity-one hidden choices.
    Scaling by the common conditioning probability is deferred. -/
def joined {R : Type*} [CommRing R] : List (R × R) → R × R
  | [] => (1,0)
  | (a,b)::xs =>
    let p := joined xs
    (a*p.1+b*p.2, b*p.1+a*p.2)

theorem signedGap {R : Type*} [CommRing R] (xs : List (R × R)) :
    (joined xs).1 - (joined xs).2 = (xs.map (fun p => p.1-p.2)).prod := by
  induction xs with
  | nil => simp [joined]
  | cons p xs ih =>
    rcases p with ⟨a,b⟩
    simp only [joined, List.map_cons, List.prod_cons]
    rw [← ih]
    ring

theorem blind {R : Type*} [CommRing R] (xs : List (R × R)) (a : R)
    (ha : (a,a) ∈ xs) : (joined xs).1 = (joined xs).2 := by
  rw [← sub_eq_zero, signedGap]
  have hz : (0:R) ∈ xs.map (fun p => p.1-p.2) :=
    List.mem_map.mpr ⟨(a,a), ha, sub_self a⟩
  exact List.prod_eq_zero hz

/-- On good menus the two conditional decision probabilities agree.
    Even a perfect decision on the remaining menus needs mass 1/3. -/
theorem menu (g p q e : ℝ) (hp : 2/3 ≤ g+p) (hq : g+q ≤ 1/3)
    (he : p ≤ e) (hn : 0 ≤ q) : 1/3 ≤ e := by
  linarith

#print axioms signedGap
#print axioms blind
#print axioms menu
end ParityReadoutCheck
