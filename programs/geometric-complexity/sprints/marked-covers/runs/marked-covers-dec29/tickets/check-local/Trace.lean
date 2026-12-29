import Mathlib.GroupTheory.SpecificGroups.Alternating

/-! Local exclusion of extra five-sheet readings. The cap and product
presentations, the sign restriction and the path transport of the common
fiber are geometric inputs. Permutations multiply rightmost first. -/

namespace LocalCheck

open Equiv Equiv.Perm

abbrev S := Perm (Fin 5)

private theorem split (s : Multiset ℕ) :
    s = 0 ∨ ∃ x t, s = x ::ₘ t := by
  induction s using Multiset.induction_on with
  | empty => exact Or.inl rfl
  | cons x t _ => exact Or.inr ⟨x, t, rfl⟩

private theorem types (s : Multiset ℕ) (size : s.sum ≤ 5)
    (parts : ∀ n ∈ s, 2 ≤ n) (sgn : (-1 : ℤˣ) ^ (s.sum + s.card) = 1) :
    s = 0 ∨ s = {2,2} ∨ s = {3} ∨ s = {5} := by
  rcases split s with rfl | ⟨a, t, rfl⟩
  · exact Or.inl rfl
  have ha := parts a (by simp)
  rcases split t with rfl | ⟨b, u, rfl⟩
  · simp only [Multiset.sum_cons, Multiset.sum_zero, add_zero] at size
    have h : a = 2 ∨ a = 3 ∨ a = 4 ∨ a = 5 := by omega
    rcases h with rfl | rfl | rfl | rfl
    · revert sgn; decide
    · exact Or.inr (Or.inr (Or.inl rfl))
    · revert sgn; decide
    · exact Or.inr (Or.inr (Or.inr rfl))
  have hb := parts b (by simp)
  rcases split u with rfl | ⟨c, v, rfl⟩
  · simp only [Multiset.sum_cons, Multiset.sum_zero, add_zero] at size
    have h : (a = 2 ∧ b = 2) ∨ (a = 3 ∧ b = 2) ∨ (a = 2 ∧ b = 3) := by omega
    rcases h with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
    · exact Or.inr (Or.inl rfl)
    · revert sgn; decide
    · revert sgn; decide
  have hc := parts c (by simp)
  simp only [Multiset.sum_cons] at size
  omega

theorem spectrum {g : S} (hg : g ∈ alternatingGroup (Fin 5)) :
    g = 1 ∨ (g^2 = 1 ∧ g.support.card = 4) ∨ g^3 = 1 ∨ g^5 = 1 := by
  have size : g.cycleType.sum ≤ 5 := by
    rw [sum_cycleType]
    exact g.support.card_le_univ.trans_eq (Fintype.card_fin 5)
  have h := mem_alternatingGroup.mp hg
  rw [sign_of_cycleType] at h
  have t := types g.cycleType size (fun _ hn => two_le_of_mem_cycleType hn) h
  rcases t with h0 | h2 | h3 | h5
  · exact Or.inl (cycleType_eq_zero.mp h0)
  · right; left
    rw [← orderOf_dvd_iff_pow_eq_one, ← lcm_cycleType, ← sum_cycleType, h2]
    decide
  · right; right; left
    rw [← orderOf_dvd_iff_pow_eq_one, ← lcm_cycleType, h3]
    decide
  · right; right; right
    rw [← orderOf_dvd_iff_pow_eq_one, ← lcm_cycleType, h5]
    decide

private theorem odd {g : S} (hg : g ∈ alternatingGroup (Fin 5)) :
    (g ^ 2 = 1 ∧ g.support.card = 4) ∨ g ^ 15 = 1 := by
  rcases spectrum hg with rfl | h | h | h
  · right; exact one_pow _
  · exact Or.inl h
  · right; rw [show 15 = 3 * 5 by rfl, pow_mul, h, one_pow]
  · right; rw [show 15 = 5 * 3 by rfl, pow_mul, h, one_pow]

private theorem thirty {g : S} (hg : g ∈ alternatingGroup (Fin 5)) :
    g ^ 30 = 1 := by
  rcases odd hg with ⟨h, _⟩ | h
  · rw [show 30 = 2 * 15 by rfl, pow_mul, h, one_pow]
  · rw [show 30 = 15 * 2 by rfl, pow_mul, h, one_pow]

private theorem fifteen {g : S} (h : g ^ 2 = 1) : g ^ 15 = g := by
  rw [show 15 = 2 * 7 + 1 by rfl, pow_succ, pow_mul, h, one_pow, one_mul]

private theorem selfInv {g : S} (h : g ^ 2 = 1) : g⁻¹ = g := by
  rw [sq] at h
  exact (mul_eq_one_iff_eq_inv.mp h).symm

theorem filling {m c : S} (hc : c ∈ alternatingGroup (Fin 5))
    (relation : m * c ^ 15 = 1) (ne : m ≠ 1) :
    m ^ 2 = 1 ∧ m.support.card = 4 := by
  rcases odd hc with ⟨h, count⟩ | h
  · rw [fifteen h, mul_eq_one_iff_eq_inv, selfInv h] at relation
    exact relation.symm ▸ (show c ^ 2 = 1 ∧ c.support.card = 4 from ⟨h, count⟩)
  · rw [h, mul_one] at relation
    contradiction

/-- The shared central power is an involution or trivial since its
order divides both six and ten. This avoids a centralizer calculation. -/
theorem central {a b m : S}
    (ha : a ∈ alternatingGroup (Fin 5)) (hb : b ∈ alternatingGroup (Fin 5))
    (rel : a ^ 3 = b ^ 5) (mer : m = a⁻¹ * b ^ 2) :
    a ^ 3 = 1 ∨ a ^ 3 = m := by
  have ten : (a ^ 3) ^ 10 = 1 := by rw [← pow_mul]; exact thirty ha
  have six : (a ^ 3) ^ 6 = 1 := by rw [rel, ← pow_mul]; exact thirty hb
  have two : (a ^ 3) ^ 2 = 1 := by
    have twelve : (a ^ 3) ^ (10 + 2) = 1 := by
      rw [show 10 + 2 = 6 * 2 by rfl, pow_mul, six, one_pow]
    rwa [pow_add, ten, one_mul] at twelve
  by_cases trivial : a ^ 3 = 1
  · exact Or.inl trivial
  right
  have a2 : a ^ 2 = 1 := by
    rcases odd ha with h | h
    · exact h.1
    apply False.elim
    apply trivial
    have five : (a ^ 3) ^ 5 = 1 := by rw [← pow_mul]; exact h
    rwa [show 6 = 5 + 1 by rfl, pow_succ, five, one_mul] at six
  have b2 : b ^ 2 = 1 := by
    rcases odd hb with h | h
    · exact h.1
    apply False.elim
    apply trivial
    have three : (a ^ 3) ^ 3 = 1 := by rw [rel, ← pow_mul]; exact h
    rwa [show 3 = 2 + 1 by rfl, pow_succ, two, one_mul] at three
  rw [mer, selfInv a2, b2, mul_one, show 3 = 2 + 1 by rfl, pow_succ, a2, one_mul]

def longitude (a m : S) := a ^ 3 * (m ^ 15)⁻¹

theorem cap {a b m : S}
    (ha : a ∈ alternatingGroup (Fin 5)) (hb : b ∈ alternatingGroup (Fin 5))
    (rel : a ^ 3 = b ^ 5) (mer : m = a⁻¹ * b ^ 2) (hm : m ^ 2 = 1) :
    longitude a m = 1 ∨ longitude a m = m := by
  unfold longitude
  rw [fifteen hm, selfInv hm]
  rcases central ha hb rel mer with h | h
  · right; rw [h, one_mul]
  · left; rw [h, ← sq, hm]

/-- Only the local fibers must be transported to one another.
The two cap frames are independent. -/
theorem pair {m n x y t : S}
    (transport : t * n * t⁻¹ = m)
    (hx : x = 1 ∨ x = m) (hy : y = 1 ∨ y = n)
    (hm : m ^ 2 = 1) (count : m.support.card = 4) :
    x.support.card = (if x = 1 then 0 else 4) ∧
    y.support.card = (if y = 1 then 0 else 4) ∧
    (x * (t * y * t⁻¹)⁻¹).support.card =
      (if (x = 1 ↔ y = 1) then 0 else 4) := by
  have hn : n.support.card = 4 := by
    rw [← transport, ← sum_cycleType, cycleType_conj, sum_cycleType] at count
    exact count
  have mne : m ≠ 1 := by intro h; simp [h] at count
  have nne : n ≠ 1 := by intro h; simp [h] at hn
  rcases hx with rfl | rfl <;> rcases hy with rfl | rfl <;>
    simp [transport, mne, nne, count, hn, selfInv hm, ← sq, hm]

#print axioms filling
#print axioms cap
#print axioms pair

end LocalCheck
