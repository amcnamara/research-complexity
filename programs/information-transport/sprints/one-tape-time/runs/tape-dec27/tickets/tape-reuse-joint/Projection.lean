import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CommonPositive
open Finset

/-- The two varying factors add on a binary branch. Other factors
    need only dominate the corresponding factors on both sides. -/
private theorem combine {x y a b c d t : ℕ}
    (h : x^2 ≤ a*b*t) (k : y^2 ≤ c*d*t) :
    (x+y)^2 ≤ (a+c)*(b+d)*t := by
  have cross : 2*x*y ≤ a*d*t+c*b*t := by
    apply Nat.mul_self_le_mul_self_iff.mp
    have w : 4*(x^2*y^2) ≤ 4*(a*b*t*(c*d*t)) :=
      Nat.mul_le_mul_left _ (Nat.mul_le_mul h k)
    nlinarith only [w, two_mul_le_add_sq (a*d*t) (c*b*t)]
  nlinarith only [h,k,cross]

variable {α ι β : Type} [DecidableEq β] [DecidableEq ι]

/-- Each pair of seeds can be distinguished by a binary test that is
    separately determined by two distinct observations. -/
def Doubled (L : Finset ι) (V : ι → α → β) : Prop :=
  ∀ x y : α, x ≠ y →
    ∃ i ∈ L, ∃ j ∈ L, i ≠ j ∧ ∃ p : α → Bool, p x ≠ p y ∧
      (∀ u v, V i u = V i v → p u = p v) ∧
      (∀ u v, V j u = V j v → p u = p v)

theorem doubleCover (L : Finset ι) (V : ι → α → β) (C : Doubled L V)
    (E : Finset α) : E.card^2 ≤ ∏ i ∈ L, (E.image (V i)).card := by
  classical
  induction E using Finset.strongInductionOn with
  | _ E ih =>
    by_cases small : E.card ≤ 1
    · by_cases emp : E = ∅
      · simp [emp]
      have pos : 0 < ∏ i ∈ L, (E.image (V i)).card := by
        exact prod_pos fun i _ => card_pos.mpr ((nonempty_iff_ne_empty.mpr emp).image _)
      exact le_trans (by simpa [sq] using Nat.mul_self_le_mul_self small) pos
    obtain ⟨x,hx,y,hy,ne⟩ := one_lt_card.mp (Nat.lt_of_not_ge small)
    obtain ⟨i,hi,j,hj,neij,p,diff,ci,cj⟩ := C x y ne
    let A := E.filter (fun z => p z = p x)
    let B := E.filter (fun z => p z ≠ p x)
    have sa : A ⊂ E :=
      ⟨filter_subset _ _, fun h => diff ((mem_filter.mp (h hy)).2.symm)⟩
    have sb : B ⊂ E :=
      ⟨filter_subset _ _, fun h => (mem_filter.mp (h hx)).2 rfl⟩
    have split : A ∪ B = E := by
      ext z
      by_cases h : p z = p x <;> simp [A,B,h]
    have no : ∀ u ∈ A, ∀ v ∈ B, p u ≠ p v := by
      intro u hu v hv eq
      exact (mem_filter.mp hv).2 (eq.symm.trans (mem_filter.mp hu).2)
    have dis : Disjoint A B := disjoint_left.mpr fun z ha hb => no z ha z hb rfl
    let N := fun (F : Finset α) (l : ι) => (F.image (V l)).card
    have add (l : ι) (h : ∀ u v, V l u = V l v → p u = p v) :
        N E l = N A l + N B l := by
      have sep : Disjoint (A.image (V l)) (B.image (V l)) := by
        apply disjoint_left.mpr
        intro z ha hb
        obtain ⟨u,hu,rfl⟩ := mem_image.mp ha
        obtain ⟨v,hv,e⟩ := mem_image.mp hb
        exact no u hu v hv (h u v e.symm)
      change (E.image (V l)).card = _
      rw [← split, image_union, card_union_of_disjoint sep]
    let R := (L.erase i).erase j
    have both (F : Finset α) :
        (∏ l ∈ L, N F l) = N F i * N F j * ∏ l ∈ R, N F l := by
      have hj' : j ∈ L.erase i := mem_erase.mpr ⟨neij.symm,hj⟩
      rw [← mul_prod_erase L (N F) hi, ← mul_prod_erase _ (N F) hj', mul_assoc]
    have side (F : Finset α) (hs : F ⊂ E) :
        F.card^2 ≤ N F i * N F j * ∏ l ∈ R, N E l := by
      have sub := ih F hs
      change F.card^2 ≤ ∏ l ∈ L, N F l at sub
      rw [both] at sub
      exact sub.trans (Nat.mul_le_mul_left _ (prod_le_prod (fun _ _ => Nat.zero_le _)
        fun l _ => card_le_card (image_mono (V l) hs.1)))
    have count : E.card = A.card + B.card := by rw [← split, card_union_of_disjoint dis]
    change E.card^2 ≤ ∏ l ∈ L, N E l
    rw [count, both, add i ci, add j cj]
    exact combine (side A sa) (side B sb)

#print axioms doubleCover
end CommonPositive
