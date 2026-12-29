import Mathlib.Logic.Equiv.Defs

namespace FixedArity

variable {X R : Type}

def composite (S P : X → X × R) (v : X × R) := P (S v.1).1
def projected (S P : X → X × R) (x : X) := (P (S x).1).1

/-- Neither map reads the deleted positions, including in its deleted records. -/
def deleteEquiv (S P : X → X × R) :
    {v : X × R // composite S P v = v} ≃ {x : X // projected S P x = x} where
  toFun v := ⟨v.val.1, congrArg Prod.fst v.property⟩
  invFun x := ⟨P (S x.val).1, by
    change P (S (projected S P x.val)).1 = _
    rw [x.property]⟩
  left_inv v := Subtype.ext v.property
  right_inv x := Subtype.ext x.property

theorem oddCycle (t : Bool) (b : ℕ → Bool) (n : ℕ)
    (step : ∀ i, i < n → b i = b (i+1)) (last : b n = (t && !b 0)) :
    t = false ∧ ∀ i, i ≤ n → b i = false := by
  have same : ∀ i, i ≤ n → b i = b 0 := by
    intro i hi
    induction i with
    | zero => rfl
    | succ j ih => exact (step j hi).symm.trans (ih (Nat.le_of_succ_le hi))
  have key : b 0 = (t && !b 0) := (same n (Nat.le_refl _)).symm.trans last
  have force : ∀ u v : Bool, v = (u && !v) → u = false ∧ v = false := by
    intro u v
    cases u <;> cases v <;> decide
  obtain ⟨ht, hb⟩ := force t (b 0) key
  exact ⟨ht, fun i hi => (same i hi).trans hb⟩

/-- Once tests cover the projected nonzero tails, every surviving tail is zero.
The even bits vanish directly by the constant predecessor records. -/
theorem onlyZero {I : Type} (S P : X → X × R) (z : X) (test : I → X → Bool)
    (cover : ∀ x, projected S P x = x → x ≠ z → ∃ i, test i x = true)
    (x : X) (tail : projected S P x = x) (n : ℕ) (b : I → ℕ → Bool)
    (step : ∀ i j, j < n → b i j = b i (j+1))
    (last : ∀ i, b i n = (test i x && !b i 0)) :
    x = z ∧ ∀ i j, j ≤ n → b i j = false := by
  have all := fun i => oddCycle (test i x) (b i) n (step i) (last i)
  refine ⟨?_, fun i => (all i).2⟩
  by_contra hn
  obtain ⟨i, hi⟩ := cover x tail hn
  exact Bool.noConfusion (hi.symm.trans (all i).1)

end FixedArity

#print axioms FixedArity.deleteEquiv
#print axioms FixedArity.oddCycle
#print axioms FixedArity.onlyZero
