import Mathlib.Logic.Function.Iterate

namespace Survivor.Cut
open Function
variable {I : Type}

/-- A one in the head forces a one in the tail. From a one in the tail,
    the backward copy forces a one in the next head. -/
theorem constantLink (next : I → I) (orbit : ∀ i j, ∃ n, next^[n] i = j)
    (x y : I → Bool) (f : ∀ i, y i = true → x i = true)
    (p : ∀ i, x i = y (next i)) (i j : I) : x i = x j ∧ y j = x j := by
  have up : ∀ a b, x a = true → x b = true := by
    intro a b ha
    obtain ⟨n,rfl⟩ := orbit a b
    induction n with
    | zero => exact ha
    | succ n ih =>
      rw [iterate_succ_apply']
      exact f _ ((p _).symm.trans ih)
  have eq : ∀ a b, x a = x b := by
    intro a b
    cases ha : x a with
    | true => exact (up a b ha).symm
    | false =>
      cases hb : x b with
      | false => rfl
      | true =>
        have e := up b a hb
        rw [ha] at e
        contradiction
  obtain ⟨n,h⟩ := orbit (next j) j
  let u := next^[n] j
  have hit : next u = j := by
    exact (iterate_succ_apply' next n j).symm.trans ((iterate_succ_apply next n j).trans h)
  exact ⟨eq _ _,by rw [← hit,← p]; exact eq _ _⟩

theorem zeroLink (next : I → I) (orbit : ∀ i j, ∃ n, next^[n] i = j)
    (x y : I → Bool) (f : ∀ i, y i = true → x i = true)
    (p : ∀ i, x i = y (next i)) (chosen : I) (cut : y chosen = false) :
    ∀ j, x j = false ∧ y j = false := by
  intro j
  have a := constantLink next orbit x y f p j chosen
  have b := constantLink next orbit x y f p j j
  have o := a.1.trans (a.2.symm.trans cut)
  exact ⟨o,b.2.trans o⟩

theorem prefixCut {L i t : Nat} (le : i ≤ L) :
    (t < L ∧ decide (i ≤ t) = false) ↔ t < i := by
  simp
  omega

theorem changesInside {d i L : Nat} (a : d < i) (b : i+d ≤ L) :
    decide (i ≤ d) ≠ decide (i ≤ L-d) := by
  simp [show ¬ i ≤ d by omega, show i ≤ L-d by omega]

#print axioms constantLink
#print axioms zeroLink
#print axioms prefixCut
#print axioms changesInside
end Survivor.Cut
