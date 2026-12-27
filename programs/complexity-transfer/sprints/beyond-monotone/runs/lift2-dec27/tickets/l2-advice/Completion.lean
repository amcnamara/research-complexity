import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.Ring

/-! Project to one star, then correct all stars with one live input.
The original correctness premise is restricted to live inputs. Different
stars and different hypothetical tuples can have different completions. -/
namespace Advice
open Finset
abbrev Bit := ZMod 2

variable {E W X Y Z : Type*}

structure Model (E W X Y Z : Type*) where
  star : W → Finset E
  charge : W → Bit
  word : X → Y → Z
  good : W → Z → Prop
  correct : W → Z → Prop
  live : Y → Prop
  same : W → Y → Y → Prop
  B : Y → E → Bit
  s : X → E → Bit
  L : Y → E → Bit
  original : ∀ w x y, live y → correct w (word x y) →
    (∑ f ∈ star w, (B y f + s x f * L y f)) = charge w
  project : ∀ w x y, good w (word x y) → ∃ t, live t ∧ same w y t
  matchDiff : ∀ w y t, same w y t → ∀ f ∈ star w, L y f = L t f
  preserve : ∀ w y t, same w y t → ∀ x, good w (word x y) → correct w (word x t)
  atSelf : ∀ w x y, good w (word x y) → correct w (word x y)

namespace Model
variable (M : Model E W X Y Z)

/-- Both rows can use one completion at this star. The common terms may
be different on every other completion. -/
theorem local_row (w : W) (x u : X) (y : Y)
    (hx : M.good w (M.word x y)) (hu : M.good w (M.word u y)) :
    (∑ f ∈ M.star w, M.s x f * M.L y f) = ∑ f ∈ M.star w, M.s u f * M.L y f := by
  obtain ⟨t,live,eq⟩ := M.project w x y hx
  have one (r : X) (ok : M.good w (M.word r y)) :
      (∑ f ∈ M.star w, M.B t f) + (∑ f ∈ M.star w, M.s r f * M.L y f) = M.charge w := by
    rw [← sum_add_distrib, ← M.original w r t live (M.preserve w y t eq r ok)]
    exact sum_congr rfl fun f hf => by rw [M.matchDiff w y t eq f hf]
  exact add_left_cancel ((one x hx).trans (one u hu).symm)

/-- The two hypothetical inputs may have no cell edit at all between
their live completions. Only their fixed-advice differences matter. -/
theorem edit [Fintype E] (P : E → Prop) (x u : X) (y t : Y)
    (forest : ∀ S : Finset E, S.Nonempty → (∀ f ∈ S, P f) →
      ∃ w i, i ∈ S ∧ i ∈ M.star w ∧ ∀ j ∈ S, j ∈ M.star w → j = i)
    (off : ∀ f, ¬ P f → M.L y f = M.L t f)
    (remote : ∀ w, (∃ f ∈ M.star w, P f) →
      M.good w (M.word x y) ∧ M.good w (M.word u y) ∧
      M.good w (M.word x t) ∧ M.good w (M.word u t)) :
    ∀ h, M.s x h = M.s u h ∨ M.L y h = M.L t h := by
  classical
  let d (f : E) := (M.s x f - M.s u f) * (M.L y f - M.L t f)
  have expand (f : E) : d f =
      (M.s x f * M.L y f - M.s u f * M.L y f) -
      (M.s x f * M.L t f - M.s u f * M.L t f) := by unfold d; ring
  have zero : ∀ h, d h = 0 := by
    intro h
    by_contra nz
    let T := univ.filter fun f => d f ≠ 0
    have mem (f : E) : f ∈ T ↔ d f ≠ 0 := by simp [T]
    have sub (f) (hf : f ∈ T) : P f := by
      by_contra bad
      exact (mem f).mp hf (by simp [d,off f bad])
    obtain ⟨w,i,hi,iw,only⟩ := forest T ⟨h,(mem h).mpr nz⟩ sub
    obtain ⟨xy,uy,xt,ut⟩ := remote w ⟨i,iw,sub i hi⟩
    have atStar : ∑ f ∈ M.star w, d f = 0 := by
      simp_rw [expand, sum_sub_distrib, M.local_row w x u y xy uy,
        M.local_row w x u t xt ut, sub_self]
    rw [sum_eq_single_of_mem i iw (fun j hj ji => by
      by_contra ne
      exact ji (only j ((mem j).mpr ne) hj))] at atStar
    exact (mem i).mp hi atStar
  have bit : ∀ i j k l : Bit, (i-j)*(k-l) = 0 → i = j ∨ k = l := by decide
  exact fun h => bit _ _ _ _ (zero h)

/-- Flat hypothetical words need not be live. The last witness y0 is live
and is shared across the whole graph. Its witnessing rows may vary. -/
theorem mask (b : Y → E → Bit) (flatWord : Z → Y)
    (flat : ∀ x z, M.word x (flatWord z) = z)
    (joint : ∀ z z', ∃ x u y, M.word x y = z ∧ M.word u y = z')
    (localEq : ∀ w x y, M.good w (M.word x y) → ∀ f ∈ M.star w,
      b y f + M.s x f * M.L y f =
        b (flatWord (M.word x y)) f + M.s x f * M.L (flatWord (M.word x y)) f)
    (y0 : Y) (live : M.live y0) (witness : ∀ w, ∃ x, M.good w (M.word x y0)) :
    ∀ w x y, M.good w (M.word x y) →
      (∑ f ∈ M.star w, (M.B y0 f - b y0 f + (b y f + M.s x f * M.L y f))) = M.charge w := by
  intro w x y good
  let val (r : X) (t : Y) := ∑ f ∈ M.star w, (b t f + M.s r f * M.L t f)
  have row (r u : X) (t : Y) (hr : M.good w (M.word r t)) (hu : M.good w (M.word u t)) :
      val r t = val u t := by
    unfold val
    rw [sum_add_distrib, sum_add_distrib, M.local_row w r u t hr hu]
  have flatten (r : X) (t : Y) (hr : M.good w (M.word r t)) :
      val r t = val r (flatWord (M.word r t)) := sum_congr rfl (localEq w r t hr)
  have replace (r u : X) (t v : Y) (hr : M.good w (M.word r t))
      (eq : M.word r t = M.word u v) : val r t = val u v := by
    have hu : M.good w (M.word u v) := eq ▸ hr
    rw [flatten r t hr, flatten u v hu, eq]
    exact row _ _ _ (by rw [flat]; exact hu) (by rw [flat]; exact hu)
  obtain ⟨r,hr⟩ := witness w
  obtain ⟨i,j,t,hi,hj⟩ := joint (M.word x y) (M.word r y0)
  have gi : M.good w (M.word i t) := hi.symm ▸ good
  have gj : M.good w (M.word j t) := hj.symm ▸ hr
  have e : val x y = val r y0 :=
    (replace x i y t good hi.symm).trans ((row i j t gi gj).trans (replace j r t y0 gj hj))
  rw [sum_add_distrib]
  change (∑ f ∈ M.star w, (M.B y0 f - b y0 f)) + val x y = _
  rw [e, ← M.original w r y0 live (M.atSelf w r y0 hr)]
  unfold val
  rw [← sum_add_distrib]
  exact sum_congr rfl fun _ _ => by ring

#print axioms local_row
#print axioms edit
#print axioms mask
end Model
end Advice
