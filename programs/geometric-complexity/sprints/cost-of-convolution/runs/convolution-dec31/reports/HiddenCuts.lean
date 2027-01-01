import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Supporting steps for the normal-space test. Selection of the face, averaging
   over partitions, and the application to a fixed lift are hand arguments. -/
namespace HiddenCuts
open Module LinearMap

variable {E V H : Type*}
variable [AddCommGroup E] [Module ℝ E] [FiniteDimensional ℝ E]
variable [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]
variable [AddCommGroup H] [Module ℝ H]

/-- A partial certificate read on a linear section has image in U.
    If it is zero on the residuals, its image also lies in S. -/
theorem partial_rank (T : E →ₗ[ℝ] V) (A : E →ₗ[ℝ] H) (U S : Submodule ℝ V)
    (cover : ∀ x, T x ∈ U) (van : ∀ x, A x = 0 → T x ∈ S) :
    finrank ℝ (range T) ≤ finrank ℝ (range A) + finrank ℝ ↥(U ⊓ S) := by
  let P := T.domRestrict (ker A)
  have sub : range P ≤ U ⊓ S := by
    rintro _ ⟨x, rfl⟩
    exact ⟨cover x, van x (mem_ker.mp x.property)⟩
  have ksub : (ker P).map (ker A).subtype ≤ ker T := by
    rintro _ ⟨x, hx, rfl⟩
    exact mem_ker.mpr (mem_ker.mp hx)
  have h := Submodule.finrank_mono ksub
  rw [Submodule.finrank_map_subtype_eq] at h
  have := Submodule.finrank_mono sub
  have a := T.finrank_range_add_finrank_ker
  have b := A.finrank_range_add_finrank_ker
  have c := P.finrank_range_add_finrank_ker
  omega

/-- Complementary rounds determine the remaining good rows, so their
    joint kernel is zero. Their surviving dimensions add to at most the old one. -/
theorem opposite (P N : E →ₗ[ℝ] H) (sep : ∀ x, P x = 0 → N x = 0 → x = 0) :
    finrank ℝ (ker P) + finrank ℝ (ker N) ≤ finrank ℝ E := by
  have h : ker P ⊓ ker N = ⊥ := by
    apply eq_bot_iff.mpr
    intro x hx
    have hz := sep x (mem_ker.mp hx.1) (mem_ker.mp hx.2)
    rw [hz]
    exact Submodule.zero_mem _
  have hdim := (ker P).finrank_sup_add_finrank_inf_eq (ker N)
  rw [h, finrank_bot, add_zero] at hdim
  rw [← hdim]
  exact Submodule.finrank_le _

/-- Passing from a linear graph to an extension costs at most its vertical
    kernel dimension. -/
theorem graph_error (A : E →ₗ[ℝ] V) (B : Submodule ℝ V) (f : E →ₗ[ℝ] H)
    (van : ∀ x, f x = 0 → A x ∈ B) :
    finrank ℝ (ker f) ≤ finrank ℝ (ker A) + finrank ℝ B := by
  let P := A.domRestrict (ker f)
  have sub : range P ≤ B := by
    rintro _ ⟨x, rfl⟩
    exact van x (mem_ker.mp x.property)
  have ksub : (ker P).map (ker f).subtype ≤ ker A := by
    rintro _ ⟨x, hx, rfl⟩
    exact mem_ker.mpr (mem_ker.mp hx)
  have h := Submodule.finrank_mono ksub
  rw [Submodule.finrank_map_subtype_eq] at h
  have := Submodule.finrank_mono sub
  have c := P.finrank_range_add_finrank_ker
  omega

/-- A cut reading vanishes on all sums of two supported moves. -/
theorem read_cut (P N : E →ₗ[ℝ] H) (L R : Submodule ℝ E)
    (tot : ∀ x, P x + N x = 0)
    (left : ∀ x ∈ L, N x = 0) (right : ∀ x ∈ R, P x = 0) :
    finrank ℝ (range P) + finrank ℝ ↥(L ⊔ R) ≤ finrank ℝ E := by
  have sub : L ⊔ R ≤ ker P := by
    refine sup_le ?_ ?_
    · intro x hx
      exact mem_ker.mpr (by simpa only [left x hx, add_zero] using tot x)
    · exact fun x hx => mem_ker.mpr (right x hx)
  have := Submodule.finrank_mono sub
  have h := P.finrank_range_add_finrank_ker
  omega

/-- The two choices of flipped coordinate recover a signed pair contrast. -/
theorem swap (si sj ai bi aj bj : ℝ)
    (one : (1+si)*ai+(1-si)*bi = (1+sj)*aj+(1-sj)*bj)
    (zero : (1-si)*ai+(1+si)*bi = (1-sj)*aj+(1+sj)*bj) :
    si * (ai-bi) = sj * (aj-bj) := by linarith

/-- The product of the two odd-reference penalties gives the projected normal. -/
theorem mixed (a b s t : ℝ) :
    (a-2*s)*(b-2*t) - (a-2*s)*b - a*(b-2*t) + a*b = 4*s*t := by ring

/-- Restriction to actual winning columns forces the partial reading on
    the section to factor through the hidden correction. -/
theorem cancel (u v x y : ℝ) (a : u + x = 0) (b : v + y = 0)
    (hidden : x = y) : u = v := by linarith

/-- Sum the cut prices over the boundaries of the tree components. -/
theorem product_bound (p b H cuts w total missed : ℕ)
    (price : p*p ≤ total + missed) (err : 2*missed ≤ p*p)
    (sides : total ≤ 2*cuts*w) (chop : cuts*H ≤ 2*b) :
    p*p*H ≤ 8*b*w := by
  have step : p*p ≤ 4*cuts*w := by nlinarith
  have a := Nat.mul_le_mul_right H step
  have c := Nat.mul_le_mul_right w chop
  nlinarith

#print axioms partial_rank
#print axioms opposite
#print axioms graph_error
#print axioms read_cut
#print axioms swap
#print axioms mixed
#print axioms cancel
#print axioms product_bound
end HiddenCuts
