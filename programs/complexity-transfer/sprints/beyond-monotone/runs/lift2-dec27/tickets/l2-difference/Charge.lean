import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.Ring

/-! The incidence arguments before and after local interpolation. -/
namespace Difference
open Finset
abbrev Bit := ZMod 2

variable {E W X Y Z : Type*}

/-- Every nonempty subgraph on the support has a leaf. -/
def forest (star : W → Finset E) (P : E → Prop) :=
  ∀ S : Finset E, S.Nonempty → (∀ f ∈ S, P f) →
    ∃ w i, i ∈ S ∧ i ∈ star w ∧ ∀ j ∈ S, j ∈ star w → j = i

def see (B L : Y → E → Bit) (s : X → E → Bit) (x : X) (y : Y) (f : E) :=
  B y f + s x f * L y f

/-- Change any number of cells of a single table. The two rows can read
different words, provided all four evaluations are correct at endpoints
of the forest. No support condition is imposed on B. -/
theorem editLaw [Fintype E] (star : W → Finset E) (P : E → Prop)
    (B L : Y → E → Bit) (s : X → E → Bit) (charge : W → Bit)
    (a b : X) (y z : Y) (tree : forest star P)
    (outside : ∀ f, ¬ P f → L y f = L z f)
    (good : ∀ w, (∃ i ∈ star w, P i) → ∀ x, x = a ∨ x = b →
      ∀ t, t = y ∨ t = z → (∑ f ∈ star w, see B L s x t f) = charge w) :
    ∀ h, s a h = s b h ∨ L y h = L z h := by
  classical
  let d (f : E) := (s a f - s b f) * (L y f - L z f)
  have four (f : E) : d f = (see B L s a y f - see B L s b y f) -
      (see B L s a z f - see B L s b z f) := by
    dsimp [d,see]
    ring
  have zero : ∀ h, d h = 0 := by
    intro h
    by_contra bad
    let T := univ.filter (fun f => d f ≠ 0)
    have mem (f) : f ∈ T ↔ d f ≠ 0 := by simp [T]
    have sub : ∀ f ∈ T, P f := by
      intro f hf
      by_contra no
      exact (mem f).mp hf (by simp [d, outside f no])
    obtain ⟨w,i,hi,iw,one⟩ := tree T ⟨h,(mem h).mpr bad⟩ sub
    have g := good w ⟨i,iw,sub i hi⟩
    have total : ∑ f ∈ star w, d f = 0 := by
      simp_rw [four, sum_sub_distrib, g a (Or.inl rfl) y (Or.inl rfl),
        g b (Or.inr rfl) y (Or.inl rfl), g a (Or.inl rfl) z (Or.inr rfl),
        g b (Or.inr rfl) z (Or.inr rfl), sub_self]
    rw [sum_eq_single_of_mem i iw (fun j hj ji => by
      by_contra nz
      exact ji (one j ((mem j).mpr nz) hj))] at total
    exact (mem i).mp hi total
  intro h
  have prod := zero h
  unfold d at prod
  have splitBit : ∀ i j k l : Bit, (i-j)*(k-l) = 0 → i = j ∨ k = l := by decide
  exact splitBit _ _ _ _ prod

/-- A single public mask B(y0) - b(y0) works at every star. The witness
row at y0 may depend on the star. The two row-dependent parts of the two
encodings are identical and may be arbitrary. -/
theorem fixedMask (star : W → Finset E) (charge : W → Bit)
    (B b : Y → E → Bit) (a : X → Y → E → Bit)
    (word : X → Y → Z) (flatWord : Z → Y) (valid : W → Z → Prop)
    (flat : ∀ x z, word x (flatWord z) = z)
    (joint : ∀ z z', ∃ x x' y, word x y = z ∧ word x' y = z')
    (original : ∀ w x y, valid w (word x y) →
      (∑ f ∈ star w, (B y f + a x y f)) = charge w)
    (localEq : ∀ w x y, valid w (word x y) → ∀ f ∈ star w,
      b y f + a x y f =
        b (flatWord (word x y)) f + a x (flatWord (word x y)) f)
    (y0 : Y) (witness : ∀ w, ∃ x, valid w (word x y0)) :
    ∀ w x y, valid w (word x y) →
      (∑ f ∈ star w, (B y0 f - b y0 f + (b y f + a x y f))) = charge w := by
  intro w x y good
  let d (t : Y) := ∑ f ∈ star w, (B t f - b t f)
  have change (r : X) (t : Y) (ok : valid w (word r t)) :
      d t + (∑ f ∈ star w, (b t f + a r t f)) = charge w := by
    unfold d
    rw [← sum_add_distrib]
    rw [← original w r t ok]
    exact sum_congr rfl (fun _ _ => by ring)
  have lift (r : X) (t : Y) (ok : valid w (word r t)) :
      d t = d (flatWord (word r t)) := by
    have h := change r t ok
    rw [sum_congr rfl (localEq w r t ok)] at h
    exact add_right_cancel (h.trans
      (change r _ (by rw [flat]; exact ok)).symm)
  obtain ⟨r,hr⟩ := witness w
  obtain ⟨p,q,t,hp,hq⟩ := joint (word r y0) (word x y)
  have left := lift p t (by rw [hp]; exact hr)
  have right := lift q t (by rw [hq]; exact good)
  rw [hp] at left
  rw [hq] at right
  have eq : d y0 = d y :=
    (lift r y0 hr).trans ((left.symm.trans right).trans (lift x y good).symm)
  rw [sum_add_distrib]
  exact (congrArg (fun D => D + ∑ f ∈ star w, (b y f + a x y f)) eq).trans
    (change x y good)

#print axioms editLaw
#print axioms fixedMask
end Difference
