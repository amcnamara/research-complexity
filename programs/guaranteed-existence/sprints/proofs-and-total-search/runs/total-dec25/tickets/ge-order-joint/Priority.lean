import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace Priority

open Finset
open scoped Classical

variable {n : ℕ}
abbrev Input (n : ℕ) := Fin n → Fin n → Prop

structure Cube (n : ℕ) where
  ones : Input n
  zeros : Input n

def Hits (p : Cube n) (x : Input n) :=
  (∀ i j, p.ones i j → x i j) ∧ (∀ i j, p.zeros i j → ¬ x i j)

def Star (p : Cube n) :=
  (∃ i, ∀ j, p.ones i j) ∨ (∃ j, ∀ i, p.zeros i j)

def UniqueRow (x : Input n) :=
  ∃ i, (∀ j, x i j) ∧ ∀ r, (∀ j, x r j) → r = i

def sparseZeros (f : Fin n → Fin n) : Input n :=
  fun i j => f i ≠ j

def promote (f : Fin n → Fin n) (i : Fin n) : Input n :=
  fun r j => r = i ∨ f r ≠ j

theorem unique (f : Fin n → Fin n) (i : Fin n) : UniqueRow (promote f i) := by
  refine ⟨i, fun _ => Or.inl rfl, ?_⟩
  intro r h
  exact (h (f r)).resolve_right (fun q => q rfl)

/-- If two sparse-zero inputs share a term, promoting any row on which
    they differ gives a unique winner and the same term without a source. -/
theorem overlap {p : Cube n} {f g : Fin n → Fin n} (hf : Hits p (sparseZeros f))
    (hg : Hits p (sparseZeros g)) {i : Fin n} (hne : f i ≠ g i) :
    Hits p (promote f i) ∧ ¬ Star p := by
  have h : Hits p (promote f i) := by
    refine ⟨fun r j hr => Or.inr (hf.1 r j hr), ?_⟩
    intro r j hr h
    rcases h with rfl | h
    · have a : f r = j := not_not.mp (hf.2 r j hr)
      have b : g r = j := not_not.mp (hg.2 r j hr)
      exact hne (a.trans b.symm)
    · exact hf.2 r j hr h
  refine ⟨h, ?_⟩
  rintro (⟨r, hr⟩ | ⟨j, hj⟩)
  · exact hf.1 r (f r) (hr _) rfl
  · exact h.2 i j (hj _) (Or.inl rfl)

variable {T : Type} [Fintype T] (p : T → Cube n) (w : T → ℝ)

noncomputable def val (x : Input n) (t : T) : ℝ :=
  if Hits (p t) x then w t else 0

noncomputable def credit (x : Input n) (t : T) : ℝ :=
  if Star (p t) then val p w x t else 0

def Exact := ∀ x, ∑ t, val p w x t = 1
def Rule := ∀ x, UniqueRow x → ∑ t, credit p w x t = 1

theorem mandatory (hw : ∀ t, 0 < w t) (he : Exact p w) (hr : Rule p w)
    {x : Input n} (hx : UniqueRow x) (t : T) (ht : Hits (p t) x) :
    Star (p t) := by
  let dif := fun i => val p w x i - credit p w x i
  have nonneg : ∀ i ∈ univ, 0 ≤ dif i := by
    intro i _
    by_cases hs : Star (p i)
    · simp [dif, credit, hs]
    · by_cases a : Hits (p i) x
      · simpa [dif, credit, hs, val, a] using (hw i).le
      · simp [dif, credit, hs, val, a]
  have lim : dif t ≤ ∑ i, dif i := single_le_sum nonneg (mem_univ _)
  have zero : ∑ i, dif i = 0 := by
    simp only [dif, sum_sub_distrib, he x, hr x hx, sub_self]
  by_contra no
  have le : w t ≤ 0 := by simpa [dif, credit, no, val, ht] using lim.trans_eq zero
  exact (not_le_of_gt (hw t)) le

theorem atMostOne (hw : ∀ t, 0 < w t) (he : Exact p w) (hr : Rule p w)
    {f g : Fin n → Fin n} {t : T}
    (hf : Hits (p t) (sparseZeros f)) (hg : Hits (p t) (sparseZeros g)) : f = g := by
  funext i
  by_contra h
  obtain ⟨hit, no⟩ := overlap hf hg h
  exact no (mandatory p w hw he hr (unique f i) t hit)

/-- Use T equal to the merged positive support. Only row priority at
    multiplicity one is needed. No bound on literal counts is used. -/
theorem positiveBounds (hw : ∀ t, 0 < w t) (he : Exact p w) (hr : Rule p w) :
    n^n ≤ Fintype.card T ∧ (n : ℝ)^n ≤ ∑ t, w t := by
  have someHit (f : Fin n → Fin n) : ∃ t, Hits (p t) (sparseZeros f) := by
    by_contra h
    have zero : ∑ t, val p w (sparseZeros f) t = 0 := by
      apply sum_eq_zero
      intro t _
      exact if_neg (fun a => h ⟨t,a⟩)
    rw [he] at zero
    exact one_ne_zero zero
  let select := fun f => Classical.choose (someHit f)
  have hit (f) : Hits (p (select f)) (sparseZeros f) := Classical.choose_spec (someHit f)
  have inj : Function.Injective select := by
    intro f g e
    exact atMostOne p w hw he hr (hit f) (e.symm ▸ hit g)
  constructor
  · simpa [Fintype.card_fun] using Fintype.card_le_of_injective select inj
  · have cap (t : T) : ∑ f, val p w (sparseZeros f) t ≤ w t := by
      by_cases h : ∃ f, Hits (p t) (sparseZeros f)
      · obtain ⟨f,hf⟩ := h
        rw [sum_eq_single_of_mem f (mem_univ _)]
        · exact le_of_eq (if_pos hf)
        · intro g _ ne
          exact if_neg (fun hg => ne (atMostOne p w hw he hr hg hf))
      · have zero : ∑ f, val p w (sparseZeros f) t = 0 := by
          apply sum_eq_zero
          intro f _
          exact if_neg (fun a => h ⟨f,a⟩)
        exact zero.le.trans (hw t).le
    calc
      (n : ℝ)^n = ∑ f : Fin n → Fin n, ∑ t, val p w (sparseZeros f) t := by
        simp only [he _, sum_const, card_univ, Fintype.card_fun, Fintype.card_fin,
          nsmul_eq_mul, Nat.cast_pow, mul_one]
      _ = ∑ t, ∑ f, val p w (sparseZeros f) t := sum_comm
      _ ≤ ∑ t, w t := sum_le_sum fun t _ => cap t

#print axioms overlap
#print axioms mandatory
#print axioms atMostOne
#print axioms positiveBounds

end Priority
