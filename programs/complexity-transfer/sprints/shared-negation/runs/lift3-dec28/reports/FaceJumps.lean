import Mathlib.Tactic

namespace LiftThree.FaceJumps

/-- A failure of every short plateau yields a long chain of strict increases.
    The optimizing word may be different at every step. -/
theorem plateau {α : Type} (size score : α → ℕ) (adj : α → α → Prop)
    (root : α) (empty : size root = 0) (h m : ℕ)
    (bounded : ∀ a, score a < m)
    (cost : ∀ a b, adj a b → size b ≤ size a + h) :
    ∃ a, size a ≤ (m - 1) * h ∧ ∀ b, adj a b → score b ≤ score a := by
  by_contra! fail
  have build : ∀ n ≤ m, ∃ a, size a ≤ n * h ∧ n ≤ score a := by
    intro n
    induction n with
    | zero => exact fun _ => ⟨root, by simp [empty], Nat.zero_le _⟩
    | succ n ih =>
      intro step
      obtain ⟨a, ha, sa⟩ := ih (by omega)
      obtain ⟨b, link, rise⟩ := fail a
        (ha.trans (Nat.mul_le_mul_right h (by omega)))
      have hb := cost a b link
      exact ⟨b, by rw [Nat.succ_mul]; omega, by omega⟩
  obtain ⟨a, _, rise⟩ := build m le_rfl
  exact (Nat.not_le.mpr (bounded a)) rise

/-- Pairs of maximizing words in a small ball have a common transcript
    at their join. Any conflicting pair with the same label is therefore
    subject to the ambiguity bound. -/
theorem common {X : Type} (word : X → ℕ) (x y z : X) (q d dist : ℕ)
    (hx : word x = q) (hy : word y = q)
    (mono : word x ≤ word z) (top : word z ≤ q)
    (persistent : word x = word z → word y = word z → dist ≤ d) :
    dist ≤ d := by
  exact persistent (by omega) (by omega)

/-- Count points using one representative per nonempty label. -/
theorem packing {X C : Type} [Fintype C] (a : Finset X)
    (label : X → C) (dist : X → X → ℕ) (d vol : ℕ)
    (close : ∀ x ∈ a, ∀ y ∈ a, label x = label y → dist x y ≤ d)
    (cap : ∀ x ∈ a, (a.filter fun y => dist x y ≤ d).card ≤ vol) :
    a.card ≤ Fintype.card C * vol := by
  classical
  have atom (c : C) : (a.filter fun x => label x = c).card ≤ vol := by
    by_cases h : ∃ x ∈ a, label x = c
    · obtain ⟨x, ha, hc⟩ := h
      refine le_trans (Finset.card_le_card ?_) (cap x ha)
      intro y hy
      obtain ⟨inA, same⟩ := Finset.mem_filter.mp hy
      exact Finset.mem_filter.mpr ⟨inA, close x ha y inA (hc.trans same.symm)⟩
    · have nil : (a.filter fun x => label x = c) = ∅ := by
        apply Finset.eq_empty_of_forall_not_mem
        intro x hx
        obtain ⟨ha,hc⟩ := Finset.mem_filter.mp hx
        exact h ⟨x,ha,hc⟩
      simp [nil]
  calc
    a.card = ∑ c : C, (a.filter fun x => label x = c).card := by
      simp only [Finset.card_filter]
      rw [Finset.sum_comm]
      simp
    _ ≤ ∑ _ : C, vol := Finset.sum_le_sum (fun c _ => atom c)
    _ = _ := by simp

/-- Normalize the probability of a common label by averaging over centers.
    There is no need to guess the transcript as part of the label. -/
theorem collision {I : Type} [Fintype I] (hits : I → ℝ)
    (N : ℝ) (count : (Fintype.card I : ℝ) = N) :
    (∑ i, hits i)^2 ≤ N * ∑ i, (hits i)^2 := by
  rw [← count]
  have h := Finset.sum_mul_sq_le_sq_mul_sq (Finset.univ : Finset I)
    (fun _ => (1 : ℝ)) hits
  simpa using h

/-- Distinct words can start at different scores. A tie only needs to
    be excluded when both start exactly at the threshold. -/
theorem lift (t x y z : ℕ) (ax : t ≤ x) (ay : t ≤ y)
    (xz : x ≤ z) (yz : y ≤ z) (conflict : x = z → y = z → False) :
    t + 1 ≤ z := by
  by_contra! low
  exact conflict (by omega) (by omega)

#print axioms collision
#print axioms lift
#print axioms plateau
#print axioms common
#print axioms packing

end LiftThree.FaceJumps
