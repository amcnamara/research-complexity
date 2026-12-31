import Mathlib.Data.Finset.Prod
import Mathlib.LinearAlgebra.Span.Basic
import Mathlib.Tactic.Abel

namespace CommonList
open Finset Submodule
variable {F V : Type*} [Field F] [AddCommGroup V] [Module F V]

/-- One difference of old queries, scaled, plus a vector in a shared space. -/
def viaDiff (A : Finset V) (W : Submodule F V) (x : V) : Prop :=
  ∃ a ∈ A, ∃ b ∈ A, ∃ c : F, x - c • (a - b) ∈ W

theorem noCollision (A Q : Finset V) (W : Submodule F V)
    (hQ : ∀ q ∈ Q, ∃ a ∈ A, q - a ∈ W) (x : V) (hx : ¬ viaDiff A W x)
    (I : Finset F) :
    Set.InjOn (fun p : F × V => p.2 + p.1 • x) ↑(I ×ˢ Q) := by
  rintro ⟨c,p⟩ hp ⟨d,q⟩ hq h
  change p + c • x = q + d • x at h
  by_cases e : c = d
  · subst c
    exact Prod.ext rfl (add_right_cancel h)
  obtain ⟨a,ha,hpa⟩ := hQ p (mem_product.mp hp).2
  obtain ⟨b,hb,hqb⟩ := hQ q (mem_product.mp hq).2
  exfalso
  apply hx
  refine ⟨b,hb,a,ha,(c-d)⁻¹,?_⟩
  have ht : (c - d) • x - (b - a) = (q - b) - (p - a) := by
    rw [sub_smul, show c • x = q + d • x - p from by rw [← h]; abel]
    abel
  have hw : (c - d) • x - (b - a) ∈ W := ht.symm ▸ W.sub_mem hqb hpa
  simpa only [smul_sub,inv_smul_smul₀ (sub_ne_zero.mpr e)] using W.smul_mem (c-d)⁻¹ hw

variable [DecidableEq V]
/-- If no k shared corrections serve the entire digit set, the translated
    sets grow by the full factor |I| through step k+1. B tracks any
    ambient size bound stable under each step. -/
theorem grow (A D : Finset V) (I : Finset F) (B : ℕ → Set V)
    (hzero : ∀ a ∈ A, a ∈ B 0)
    (hstep : ∀ t, ∀ q ∈ B t, ∀ c ∈ I, ∀ x ∈ D, q + c • x ∈ B (t+1))
    (k : ℕ) (fail : ∀ T : Finset V, T ⊆ D → T.card ≤ k →
      ∃ x ∈ D, ¬ viaDiff A (span F (T : Set V)) x)
    (j : ℕ) (hj : j ≤ k+1) :
    ∃ T Q : Finset V, T ⊆ D ∧ T.card ≤ j ∧
      Q.card = I.card ^ j * A.card ∧ (∀ q ∈ Q, q ∈ B j) ∧
      ∀ q ∈ Q, ∃ a ∈ A, q - a ∈ span F (T : Set V) := by
  induction j with
  | zero =>
    refine ⟨∅,A,empty_subset _,le_refl _,by simp,hzero,?_⟩
    exact fun q hq => ⟨q,hq,by simp⟩
  | succ j ih =>
    obtain ⟨T,Q,hT,hc,hn,hr,hQ⟩ := ih (by omega)
    obtain ⟨x,hx,hbad⟩ := fail T hT (by omega)
    refine ⟨insert x T, (I ×ˢ Q).image (fun p => p.2 + p.1 • x),insert_subset hx hT,
      (card_insert_le _ _).trans (Nat.succ_le_succ hc),?_,?_,?_⟩
    · rw [card_image_of_injOn (noCollision A Q _ hQ x hbad I),card_product,hn,
        pow_succ',mul_assoc]
    · intro z hz
      obtain ⟨⟨c,q⟩,h,rfl⟩ := mem_image.mp hz
      obtain ⟨hc',hq⟩ := mem_product.mp h
      exact hstep j q (hr q hq) c hc' x hx
    · intro z hz
      obtain ⟨⟨c,q⟩,h,rfl⟩ := mem_image.mp hz
      obtain ⟨a,ha,hqa⟩ := hQ q (mem_product.mp h).2
      refine ⟨a,ha,?_⟩
      let W := span F (↑(insert x T) : Set V)
      have h1 : q - a ∈ W := span_mono
        (show (T : Set V) ⊆ ↑(insert x T) from fun _ h => mem_insert_of_mem h) hqa
      have h2 : x ∈ W := subset_span (mem_insert_self x T)
      change q + c • x - a ∈ W
      rw [show q + c • x - a = q - a + c • x by abel]
      exact W.add_mem h1 (W.smul_mem _ h2)

#print axioms noCollision
#print axioms grow
end CommonList
