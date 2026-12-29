import Mathlib.Tactic

namespace LiftThree.Guard.Restore

/-- A bound that sums over the tree components away from a heavy node. -/
theorem payPart (expansionMass lost : ℝ) (h : 2 ≤ lost + 1)
    (hc : expansionMass / 2 ≤ lost + 1) : expansionMass / 4 ≤ lost := by
  linarith

/-- For each count, the positions with a different count d steps earlier
    lie in an interval of length at most d. -/
theorem close (g : ℕ → ℕ) (h : Antitone g) (i j d : ℕ)
    (tie : g i = g j) (change : g (j-d) ≠ g j) : j < i + d := by
  by_contra! bad
  have hm : i ≤ j - d := by omega
  have le := h hm
  have ge := h (Nat.sub_le j d)
  exact change (le_antisymm (le.trans tie.le) ge)

/-- Price d positions per selected count without paying for its height. -/
theorem countChanges (g : ℕ → ℕ) (h : Antitone g) (d : ℕ) (S I : Finset ℕ)
    (mem : ∀ i ∈ I, g i ∈ S)
    (change : ∀ i ∈ I, g (i-d) ≠ g i) :
    I.card ≤ S.card * d := by
  classical
  by_cases hd : d = 0
  · have empty : I = ∅ := by
      ext i
      simp
      intro hi
      exact change i hi (by simp [hd])
    simp [empty]
  have pos : 0 < d := Nat.pos_of_ne_zero hd
  rw [← Finset.card_range d, ← Finset.card_product]
  apply Finset.card_le_card_of_injOn (fun i => (g i, i % d))
  · intro i hi
    exact Finset.mem_product.mpr ⟨mem i hi, Finset.mem_range.mpr (Nat.mod_lt i pos)⟩
  · intro i hi j hj eq
    obtain ⟨tie, rem⟩ := Prod.mk.inj eq
    have unique : ∀ a b : ℕ, a ≤ b → b < a + d → a % d = b % d → a = b := by
      intro a b hab near same
      have ha := Nat.mod_add_div a d
      have hb := Nat.mod_add_div b d
      by_cases hq : b / d ≤ a / d
      · have hc := Nat.mul_le_mul_left d hq
        omega
      · have hc := Nat.mul_le_mul_left d (show a / d + 1 ≤ b / d by omega)
        rw [mul_add, mul_one] at hc
        omega
    rcases le_total i j with hij | hji
    · exact unique i j hij (close g h i j d tie (change j hj)) rem
    · exact (unique j i hji (close g h j i d tie.symm (change i hi)) rem.symm).symm

/-- Count the same events by the two orders, with an exceptional set. -/
theorem twoOrders {ι : Type} (I : Finset ι) (covered good changed rare bad : ι → ℝ)
    (back : ∀ i ∈ I, covered i ≤ 2 * good i + bad i)
    (front : ∀ i ∈ I, good i ≤ changed i + rare i)
    (b d ε : ℝ) (levels : ∑ i ∈ I, changed i ≤ b * d)
    (exception : ∑ i ∈ I, (2 * rare i + bad i) ≤ ε) :
    ∑ i ∈ I, covered i ≤ 2 * (b * d) + ε := by
  calc
    _ ≤ ∑ i ∈ I, (2 * changed i + (2 * rare i + bad i)) := by
      apply Finset.sum_le_sum
      intro i hi
      linarith [back i hi, front i hi]
    _ ≤ _ := by
      rw [Finset.sum_add_distrib, ← Finset.mul_sum]
      linarith

#print axioms payPart
#print axioms close
#print axioms countChanges
#print axioms twoOrders

end LiftThree.Guard.Restore
