import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Basic
import Mathlib.Logic.Equiv.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset

open Finset

noncomputable section
namespace SwapAudit

variable {U I R : Type} {d : ℕ}

abbrev Draw (U I : Type) (d : ℕ) := U → (Fin (d+1) ↪ I)

/-! Sample the supplier word and, in each coordinate, an ordered list of
d different alternatives. The proof charges each hit of a rectangle to d
distinct draws by exchanging the actual symbol with a forbidden symbol. -/

variable [DecidableEq U] [DecidableEq I]

def word (e : Draw U I d) (v : U) := e v 0

def banned (e : Draw U I d) (v : U) : Finset I :=
  univ.image fun j : Fin d => e v j.succ

omit [DecidableEq U] in
theorem legal (e : Draw U I d) (v : U) :
    #(banned e v) = d ∧ word e v ∉ banned e v := by
  constructor
  · have inj : Function.Injective (fun j : Fin d => e v j.succ) :=
      fun _ _ h => Fin.succ_inj.mp ((e v).injective h)
    rw [banned, card_image_of_injective _ inj, card_univ, Fintype.card_fin]
  · intro h
    obtain ⟨j, _, eq⟩ := mem_image.mp h
    exact j.succ_ne_zero ((e v).injective eq)

def flip (e : Draw U I d) (v : U) (j : Fin d) : Draw U I d :=
  fun u => if u = v then (Equiv.swap 0 j.succ).toEmbedding.trans (e u) else e u

omit [DecidableEq I] in
private theorem here (e : Draw U I d) (v : U) (j : Fin d) (i : Fin (d+1)) :
    flip e v j v i = e v (Equiv.swap 0 j.succ i) := by
  simp [flip]

omit [DecidableEq I] in
private theorem undo (e : Draw U I d) (v : U) (j : Fin d) :
    flip (flip e v j) v j = e := by
  funext u
  by_cases h : u = v
  · subst u
    apply Function.Embedding.ext
    intro i
    rw [here, here]
    exact congrArg (e v) ((Equiv.swap 0 j.succ).symm_apply_apply i)
  · simp [flip, h]

/-- Two hits of the SAME rectangle cannot produce the same exchanged
draw with different coordinates or different slots. -/
private theorem recover {L : (U → I) → Prop} {Q : U → Finset I → Prop}
    (full : ∀ x v S, #S ≤ d → L x → Q v S → x v ∉ S)
    {e f : Draw U I d} {v w : U} {j k : Fin d}
    (le : L (word e)) (qe : Q v (banned e v))
    (lf : L (word f)) (qf : Q w (banned f w))
    (eq : flip e v j = flip f w k) :
    e = f ∧ v = w ∧ j = k := by
  have pos : v = w := by
    by_contra ne
    have h := congrArg (fun a : Draw U I d => a v 0) eq
    change flip e v j v 0 = flip f w k v 0 at h
    rw [here, Equiv.swap_apply_left] at h
    have there : flip f w k v = f v := by simp [flip, ne]
    rw [there] at h
    exact full _ _ _ (legal e v).1.le lf qe (mem_image.mpr ⟨j, mem_univ _, h⟩)
  subst w
  have slot : j = k := by
    by_contra ne
    have h := congrArg (fun a : Draw U I d => a v j.succ) eq
    change flip e v j v j.succ = flip f v k v j.succ at h
    rw [here, here, Equiv.swap_apply_right,
      Equiv.swap_apply_of_ne_of_ne j.succ_ne_zero (mt Fin.succ_inj.mp ne)] at h
    exact full _ _ _ (legal f v).1.le le qf (mem_image.mpr ⟨j, mem_univ _, h.symm⟩)
  subst k
  refine ⟨?_, rfl, rfl⟩
  exact (undo e v j).symm.trans (eq ▸ undo f v j)

variable [Fintype U] [Fintype I]

open scoped Classical in
def hits (d : ℕ) (L : (U → I) → Prop) (Q : U → Finset I → Prop) :
    Finset (Draw U I d × U) :=
  univ.filter fun p => L (word p.1) ∧ Q p.2 (banned p.1 p.2)

/-- Uniform mass bound for any single complete rectangle. -/
theorem charge (L : (U → I) → Prop) (Q : U → Finset I → Prop)
    (full : ∀ x v S, #S ≤ d → L x → Q v S → x v ∉ S) :
    #(hits d L Q) * d ≤ Fintype.card (Draw U I d) := by
  classical
  let encode (p : (Draw U I d × U) × Fin d) := flip p.1.1 p.1.2 p.2
  suffices #(hits d L Q ×ˢ (univ : Finset (Fin d))) ≤ #(univ : Finset (Draw U I d)) by
    simpa only [card_product, card_univ, Fintype.card_fin] using this
  apply card_le_card_of_injOn encode (fun _ _ => mem_univ _)
  rintro ⟨⟨e,v⟩, j⟩ h ⟨⟨f,w⟩, k⟩ h' eq
  obtain ⟨le, qe⟩ := (mem_filter.mp (mem_product.mp h).1).2
  obtain ⟨lf, qf⟩ := (mem_filter.mp (mem_product.mp h').1).2
  obtain ⟨rfl, rfl, rfl⟩ := recover full le qe lf qf (show flip e v j = flip f w k from eq)
  rfl

open scoped Classical in
/-- Weight one on every legal pair with a maximal forbidden set already
forces total weight at least the number of coordinates times d. Fixing one
comparison label is enough, so it is suppressed from the right predicate. -/
theorem fractional (hn : d+1 ≤ Fintype.card I)
    (A : Finset R) (L : R → (U → I) → Prop) (Q : R → U → Finset I → Prop)
    (full : ∀ a ∈ A, ∀ x v S, #S ≤ d → L a x → Q a v S → x v ∉ S)
    (weight : R → ℝ) (positive : ∀ a ∈ A, 0 ≤ weight a)
    (cover : ∀ x v S, #S = d → x v ∉ S →
      1 ≤ ∑ a ∈ A.filter (fun a => L a x ∧ Q a v S), weight a) :
    (Fintype.card U : ℝ) * d ≤ ∑ a ∈ A, weight a := by
  classical
  let N : ℝ := Fintype.card (Draw U I d)
  have hpos : 0 < N := by
    obtain ⟨e⟩ : Nonempty (Fin (d+1) ↪ I) :=
      Function.Embedding.nonempty_of_card_le (by simpa using hn)
    exact Nat.cast_pos.mpr (Fintype.card_pos_iff.mpr ⟨fun _ => e⟩)
  have low : N * Fintype.card U ≤
      ∑ a ∈ A, (#(hits d (L a) (Q a)) : ℝ) * weight a := by
    calc
      _ = ∑ _ : Draw U I d × U, (1 : ℝ) := by
        simp [N, Fintype.card_prod]
      _ ≤ ∑ p : Draw U I d × U, ∑ a ∈ A.filter
          (fun a => L a (word p.1) ∧ Q a p.2 (banned p.1 p.2)), weight a :=
        sum_le_sum fun p _ => cover _ _ _ (legal p.1 p.2).1 (legal p.1 p.2).2
      _ = _ := by
        simp only [sum_filter]
        rw [sum_comm]
        refine sum_congr rfl fun a _ => ?_
        rw [← sum_filter, sum_const, nsmul_eq_mul]
        rfl
  apply le_of_mul_le_mul_left _ hpos
  rw [← mul_assoc, mul_sum]
  refine (mul_le_mul_of_nonneg_right low (Nat.cast_nonneg d)).trans ?_
  rw [sum_mul]
  refine sum_le_sum fun a ha => ?_
  rw [mul_right_comm]
  apply mul_le_mul_of_nonneg_right _ (positive a ha)
  rw [← Nat.cast_mul]
  exact Nat.cast_le.mpr (charge _ _ (full a ha))

#print axioms charge
#print axioms fractional
end SwapAudit
