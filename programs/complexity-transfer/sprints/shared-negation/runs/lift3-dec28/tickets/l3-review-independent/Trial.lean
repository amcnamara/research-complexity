import Mathlib.Data.Nat.Basic

/-! A single good draw works for every dimension guess on one input.
The signed threshold T is encoded by moving a to the other side.
Aux j and C q have no specification in the gaps between the implications. -/
namespace IndependentReview

def Guard (a g R q n : ℕ) (Aux : ℕ → Prop) : Prop :=
  a < R + q + 2*g ∧
    ∀ j ≤ n, (∃ i : ℕ, a + j = R + q + 2*g + i*g) → ¬Aux j

/-- The short common prefix suppresses the full suffix OR. -/
theorem pass {a g R q n r e : ℕ} {Aux : ℕ → Prop}
    (pos : 0 < g) (dim : r + e = R) (near : a ≤ r + q + g)
    (small : ∀ j ≤ n, e + g ≤ j → ¬Aux j) :
    Guard a g R q n Aux := by
  refine ⟨by omega, ?_⟩
  rintro j hj ⟨i, eq⟩
  exact small j hj (by omega)

/-- The last attainable grid point suffices. This covers T ≤ 0 as well. -/
theorem block {a g R q n r e : ℕ} {Aux : ℕ → Prop}
    (pos : 0 < g) (dim : r + e = R) (limit : e ≤ n) (far : r + q + 2*g ≤ a)
    (large : ∀ j ≤ n, 0 < j → j ≤ e → e < j + g → Aux j) :
    ¬Guard a g R q n Aux := by
  rintro ⟨start, off⟩
  let gap := a - (r + q + 2*g)
  let j := e - gap % g
  have mod := Nat.mod_lt gap pos
  have rem := Nat.mod_add_div' gap g
  have eq : a + j = R + q + 2*g + gap / g * g := by
    unfold j gap at *
    omega
  have hj : j ≤ n := by unfold j; omega
  apply off j hj ⟨gap / g, eq⟩
  exact large j hj (by omega) (by unfold j; omega) (by unfold j; omega)

/-- Only three facts about the draw are required, independently of
the number of right sides, thresholds and guesses in a window. -/
theorem wholeTrial {a w n g r R d e : ℕ} (pos : 0 < g) (lo : a ≤ w) (hi : w < a + g)
    (primal : r + d = w) (dual : r + e = R) (limit : e ≤ n)
    (Aux C : ℕ → Prop) (target : Prop)
    (DualInj PrimalInj Onto : ℕ → Prop)
    (goodAux : ∀ m, e + g ≤ m + 1 → DualInj m)
    (goodFull : ∀ m, d + g ≤ m → PrimalInj m)
    (goodShort : ∀ m, m ≤ d - g → Onto m)
    (small : ∀ j ≤ n, 0 < j → DualInj (j-1) → ¬Aux j)
    (large : ∀ j ≤ n, 0 < j → j ≤ e → DualInj (j+2*g) → Aux j)
    (sound : ∀ q, PrimalInj (q+4*g) → C q → target)
    (complete : ∀ q, PrimalInj (q+4*g) → Onto (q-g) → target → C q) :
    (∃ q ≤ a, g ∣ q ∧ Guard a g R q n Aux ∧ C q) ↔ target := by
  constructor
  · rintro ⟨q, _, _, hg, hc⟩
    have bound : ¬ r + q + 2*g ≤ a := by
      intro h
      apply block pos dual limit h _ hg
      intro j hj jp je close
      exact large j hj jp je (goodAux _ (by omega))
    exact sound q (goodFull _ (by omega)) hc
  · intro h
    let q := g * ((a-r) / g)
    have le : q ≤ a-r := Nat.mul_div_le _ _
    have close : a-r < q+g := by
      have rem := Nat.mod_add_div (a-r) g
      have sm := Nat.mod_lt (a-r) pos
      unfold q
      omega
    refine ⟨q, by omega, ⟨(a-r)/g, rfl⟩, pass pos dual (by omega) ?_, ?_⟩
    · intro j hj near
      exact small j hj (by omega) (goodAux _ (by omega))
    · exact complete q (goodFull _ (by omega)) (goodShort _ (by omega)) h

#print axioms pass
#print axioms block
#print axioms wholeTrial
end IndependentReview
