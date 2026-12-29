import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Finset.Max

/-! Share all complement tests for disjoint blocks. Column j is sorted after
sorting each block. Its first output is high exactly when some load exceeds j. -/
namespace Exposure
open Finset Classical

theorem unary (x t : ℕ) (h : x ≤ t) :
    (∑ j ∈ range t, if j < x then 1 else 0 : ℕ) = x := by
  induction t with
  | zero => simp [show x = 0 by omega]
  | succ t ih =>
    rw [sum_range_succ]
    by_cases e : x = t+1
    · subst x
      have he : ∀ j ∈ range t, (if j < t+1 then 1 else 0 : ℕ) = 1 := by
        intro j hj
        rw [if_pos ((mem_range.mp hj).trans (by omega))]
      rw [sum_congr rfl he]
      simp
    · rw [ih (by omega), if_neg (by omega)]
      simp

variable {I : Type} (s : Finset I) (v : I → ℕ)

def removed (t : ℕ) : ℕ :=
  ∑ j ∈ range t, if ∃ i ∈ s, j < v i then 1 else 0

theorem remove_max (hs : s.Nonempty) {t : ℕ} (ht : ∀ i ∈ s, v i ≤ t) :
    removed s v t = (s.image v).max' (hs.image v) := by
  let m := (s.image v).max' (hs.image v)
  have hm : m ∈ s.image v := max'_mem _ _
  obtain ⟨i, hi, h⟩ := mem_image.mp hm
  have ub (l) (hl : l ∈ s) : v l ≤ m := le_max' _ _ (mem_image_of_mem v hl)
  have mt : m ≤ t := h ▸ ht i hi
  change removed s v t = m
  rw [← unary m t mt]
  apply sum_congr rfl
  intro j _
  have he : (∃ l ∈ s, j < v l) ↔ j < m :=
    ⟨fun ⟨l, hl, p⟩ => p.trans_le (ub l hl), fun p => ⟨i, hi, h.symm ▸ p⟩⟩
  simp only [he]

theorem shared (hs : s.Nonempty) {t : ℕ} (ht : ∀ i ∈ s, v i ≤ t)
    {raw remain cutoff : ℕ} (count : remain + removed s v t = raw) :
    cutoff ≤ remain ↔ ∀ i ∈ s, cutoff + v i ≤ raw := by
  rw [remove_max s v hs ht] at count
  constructor
  · intro pass i hi
    exact (Nat.add_le_add pass (le_max' _ _ (mem_image_of_mem v hi))).trans count.le
  · intro each
    obtain ⟨i, hi, h⟩ := mem_image.mp (max'_mem (s.image v) (hs.image v))
    have he := each i hi
    rw [h, ← count] at he
    omega

theorem inBand {a w t total remain load : ℕ} (count : remain + load = total)
    (ha : a ≤ total) (hb : total < a + w) :
    (a + w ≤ remain + t → load < t) ∧
    (load + w ≤ t → a + w ≤ remain + t) := by
  omega

#print axioms unary
#print axioms remove_max
#print axioms shared
#print axioms inBand
end Exposure
