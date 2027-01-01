import Active

/-! Counting a common list only once in the incidence argument of sharing.md.
The existence of a small directed dominating set is a separate input. -/
namespace Active
open Finset
noncomputable section
variable {L B D : Type} {R V J : Type*} [Fintype L] [Fintype B] [Fintype D] [Fintype J]

def InCone (P : L → V → ℝ) (s : V → ℝ) : Prop :=
  ∃ c : L → ℝ, (∀ k, 0 ≤ c k) ∧ ∀ x, s x = ∑ k, c k * P k x

lemma base {P : L → V → ℝ} {s : V → ℝ} (h : InCone P s) (Q : B → V → ℝ) :
    InCone (Sum.elim P Q) s := by
  obtain ⟨c, nn, eq⟩ := h
  refine ⟨Sum.elim c (fun _ => 0), ?_, ?_⟩
  · rintro (k | k)
    · exact nn k
    · exact le_rfl
  · intro x
    rw [Fintype.sum_sum_type]
    simpa using eq x

lemma column {P : L → V → ℝ} {s : V → ℝ} (Q : D → B → V → ℝ) (d : D)
    (h : InCone (Sum.elim P (Q d)) s) :
    InCone (Sum.elim P (fun k : D × B => Q k.1 k.2)) s := by
  classical
  obtain ⟨c, nn, eq⟩ := h
  refine ⟨Sum.elim (fun k => c (.inl k))
    (fun k : D × B => if k.1 = d then c (.inr k.2) else 0), ?_, ?_⟩
  · rintro (k | k)
    · exact nn _
    · exact ite_nonneg (nn _) le_rfl
  · intro x
    rw [eq, Fintype.sum_sum_type, Fintype.sum_sum_type, Fintype.sum_prod_type]
    simp [ite_mul]

lemma pricedTerms {P : L → V → ℝ} {s : V → ℝ} {u : J → V → ℝ}
    {w : J → ℝ} (nw : ∀ j, 0 ≤ w j)
    (eq : ∀ x, s x = ∑ j, w j * u j x)
    (terms : ∀ j, 0 < w j → InCone P (u j)) :
    InCone P s := by
  classical
  have ex : ∀ j, ∃ a : L → ℝ, (∀ k, 0 ≤ a k) ∧
      ∀ x, w j * u j x = ∑ k, a k * P k x := by
    intro j
    rcases (nw j).eq_or_lt with h | h
    · exact ⟨fun _ => 0, fun _ => le_rfl, by simp [← h]⟩
    · obtain ⟨a, na, he⟩ := terms j h
      exact ⟨fun k => w j * a k, fun k => mul_nonneg h.le (na k),
        by intro x; simp only [he, mul_sum, mul_assoc]⟩
  choose a ha using ex
  refine ⟨fun k => ∑ j, a j k, fun k => sum_nonneg fun j _ => (ha j).1 k, ?_⟩
  intro x
  rw [eq]
  simp only [fun j => (ha j).2 x, sum_mul]
  rw [sum_comm]

/-- If each residual incidence is covered at the row or profile level
by a selected column, count the common list once and b profiles per column. -/
theorem coverPrice (P : L → V → ℝ) (Q : D → B → V → ℝ)
    (S : R → V → ℝ) (U : J → V → ℝ) (w : R → J → ℝ)
    (np : ∀ k x, 0 ≤ P k x) (nq : ∀ d i x, 0 ≤ Q d i x)
    (nw : ∀ f j, 0 ≤ w f j)
    (eq : ∀ f x, S f x = ∑ j, w f j * U j x)
    (hit : ∀ f, ¬InCone P (S f) → ∀ j, 0 < w f j → ¬InCone P (U j) →
      ∃ d, InCone (Sum.elim P (Q d)) (S f) ∨ InCone (Sum.elim P (Q d)) (U j))
    {X : ℕ} (lb : WidthGE S X) :
    X ≤ Fintype.card L + Fintype.card D * Fintype.card B := by
  classical
  let N := fun k : D × B => Q k.1 k.2
  let A := Sum.elim P N
  have allRows : ∀ f, InCone A (S f) := by
    intro f
    by_contra absent
    have miss : ¬InCone P (S f) := fun h => absent (base h N)
    apply absent
    apply pricedTerms (nw f) (eq f)
    intro j hj
    by_cases paid : InCone P (U j)
    · exact base paid N
    obtain ⟨d, row | prof⟩ := hit f miss j hj paid
    · exact (absent (column Q d row)).elim
    · exact column Q d prof
  have na : ∀ k x, 0 ≤ A k x := by
    rintro (k | k) x
    · exact np k x
    · exact nq k.1 k.2 x
  unfold InCone at allRows
  choose c hc using allRows
  simpa only [Fintype.card_sum, Fintype.card_prod] using
    lb _ c A (fun f => (hc f).1) na (fun f => (hc f).2)

#print axioms coverPrice
end
end Active
