import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Linarith

/- The increment selection in degrees.md. Good can be graphicality.
The input list consists of the two ends of each open alternating trail. -/
namespace Deficit
open Finset

variable {I : Type} [DecidableEq I]

def hit (a b u : I) : ℕ := (if u = a then 1 else 0) + (if u = b then 1 else 0)
def raise (d : I → ℕ) (a b : I) : I → ℕ := fun u => d u + hit a b u
def transfer (x : I → ℕ) (a b : I) : I → ℕ :=
  fun u => x u - (if u = a then 1 else 0) + (if u = b then 1 else 0)

def movable (Good : (I → ℕ) → Prop) : Prop :=
  ∀ (x : I → ℕ) (a b : I), Good x → x b < x a → Good (transfer x a b)

theorem repair (d : I → ℕ) (G : (I → ℕ) → Prop) (move : movable G)
    (i j k : I) (ij : i ≠ j) (ik : i ≠ k)
    (loop : G (raise d i i)) (other : G (raise d j k)) :
    G (raise d i j) ∨ G (raise d i k) := by
  by_cases h : d j < d i + 2
  · left
    have ok : raise d i i j < raise d i i i := by
      simp [raise, hit, Ne.symm ij]; omega
    have eq : transfer (raise d i i) i j = raise d i j := by
      funext u
      simp only [transfer, raise, hit]
      split_ifs <;> omega
    rw [← eq]
    exact move _ i j loop ok
  · right
    have ok : raise d j k i < raise d j k j := by
      simp only [raise, hit, if_neg ij, if_neg ik, ↓reduceIte]
      split_ifs <;> omega
    have eq : transfer (raise d j k) j i = raise d i k := by
      funext u
      simp only [transfer, raise, hit]
      split_ifs <;> omega
    rw [← eq]
    exact move _ j i other ok

theorem choose {L : ℕ} (pos : 0 < L) (a b : Fin L → I)
    (d δ : I → ℕ) (G : (I → ℕ) → Prop) (move : movable G)
    (valid : ∀ t, G (raise d (a t) (b t)))
    (freq : ∀ i, (∑ t, hit (a t) (b t) i) = δ i)
    (bound : ∀ i, δ i ≤ L) :
    ∃ i j, i ≠ j ∧ G (raise d i j) ∧
      ∀ u, hit i j u ≤ δ u ∧ δ u - hit i j u ≤ L-1 := by
  have occ (t : Fin L) (i : I) (h : i = a t ∨ i = b t) : 0 < δ i := by
    rw [← freq]
    have q : 0 < hit (a t) (b t) i := by
      unfold hit
      split_ifs <;> tauto
    exact q.trans_le (single_le_sum (f := fun z => hit (a z) (b z) i)
      (fun _ _ => Nat.zero_le _) (mem_univ t))
  obtain ⟨i, hi, priority⟩ : ∃ i, 0 < δ i ∧ ((∃ u, δ u = L) → δ i = L) := by
    by_cases h : ∃ u, δ u = L
    · obtain ⟨u, hu⟩ := h
      exact ⟨u, hu.symm ▸ pos, fun _ => hu⟩
    · let z : Fin L := ⟨0, pos⟩
      exact ⟨a z, occ z _ (Or.inl rfl), fun k => (h k).elim⟩
  obtain ⟨t, ht⟩ : ∃ t, i = a t ∨ i = b t := by
    by_contra! h
    have zero : ∀ t, hit (a t) (b t) i = 0 := fun t => by
      simp [hit, (h t).1, (h t).2]
    have := freq i
    simp [zero] at this
    omega
  obtain ⟨j, ne, hj, chosen⟩ : ∃ j, i ≠ j ∧ 0 < δ j ∧ G (raise d i j) := by
    by_cases ha : i = a t
    · by_cases hb : i = b t
      · obtain ⟨s, hs, ks⟩ : ∃ s, i ≠ a s ∧ i ≠ b s := by
          by_contra! same
          have gt : (∑ _s : Fin L, (1 : ℕ)) < ∑ s, hit (a s) (b s) i := by
            apply sum_lt_sum
            · intro s _
              specialize same s
              unfold hit
              split_ifs <;> first | omega | tauto
            · exact ⟨t, mem_univ _, by simp [hit, ← ha, ← hb]⟩
          rw [freq] at gt
          simp at gt
          exact not_lt_of_ge (bound i) gt
        have loop : G (raise d i i) := by simpa only [← ha, ← hb] using valid t
        rcases repair d G move i (a s) (b s) hs ks loop (valid s) with g | g
        · exact ⟨a s, hs, occ s _ (Or.inl rfl), g⟩
        · exact ⟨b s, ks, occ s _ (Or.inr rfl), g⟩
      · exact ⟨b t, hb, occ t _ (Or.inr rfl), ha.symm ▸ valid t⟩
    · have hb := ht.resolve_left ha
      have eq : raise d i (a t) = raise d (a t) (b t) := by
        funext u
        simp only [raise, hit, ← hb]
        omega
      exact ⟨a t, ha, occ t _ (Or.inl rfl), eq.symm ▸ valid t⟩
  refine ⟨i, j, ne, chosen, ?_⟩
  intro u
  by_cases ui : u = i
  · subst u
    simp only [hit, if_neg ne, ↓reduceIte]
    specialize bound i
    omega
  by_cases uj : u = j
  · subst u
    simp only [hit, if_neg ui, ↓reduceIte]
    specialize bound j
    omega
  have total : δ i + δ u + δ j ≤ 2*L := by
    rw [← freq i, ← freq u, ← freq j, ← sum_add_distrib, ← sum_add_distrib]
    have lim : ∀ s : Fin L, hit (a s) (b s) i + hit (a s) (b s) u +
        hit (a s) (b s) j ≤ 2 := by
      intro s
      simp only [hit]
      split_ifs <;> first | omega | (exfalso; subst_vars; simp_all)
    simpa [Nat.mul_comm] using sum_le_sum (s := (univ : Finset (Fin L))) (fun s _ => lim s)
  have small : δ u ≠ L := by
    intro hu
    have := priority ⟨u, hu⟩
    omega
  simp only [hit, if_neg uj, if_neg ui]
  specialize bound u
  omega

#print axioms repair
#print axioms choose
end Deficit
