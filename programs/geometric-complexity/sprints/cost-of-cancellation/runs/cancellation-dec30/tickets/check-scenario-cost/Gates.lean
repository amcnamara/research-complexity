import Mathlib.LinearAlgebra.AffineSpace.AffineMap
import Mathlib.Data.Real.Basic
import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/- A wire is any affine map. A gate appends the positive part of an affine
   form to the existing state, so every old coordinate remains accessible.
   The binary maximum of u and v is v plus the positive part of u-v. -/
noncomputable section
open Finset
namespace Scenario

inductive Uses : {E : Type} → [AddCommGroup E] → [Module ℝ E] → (E → ℝ) → ℕ → Prop
  | output {E : Type} [AddCommGroup E] [Module ℝ E] (a : E →ᵃ[ℝ] ℝ) :
    Uses (fun x => a x) 0
  | wire {E F : Type} [AddCommGroup E] [Module ℝ E] [AddCommGroup F] [Module ℝ F]
      {f : F → ℝ} {n : ℕ} (a : E →ᵃ[ℝ] F) (p : Uses f n) :
    Uses (fun x => f (a x)) n
  | gate {E : Type} [AddCommGroup E] [Module ℝ E]
      {f : E × ℝ → ℝ} {n : ℕ} (a : E →ᵃ[ℝ] ℝ) (p : Uses f n) :
    Uses (fun x => f (x, max (a x) 0)) (n+1)

/-- Number of ternary patterns of length n with at least r ties.
    Nat subtraction gives an empty range when r exceeds n. -/
def slots (n r : ℕ) : ℕ := ∑ j ∈ range (n+1-r), 2^j * n.choose j

theorem slots_step (n r : ℕ) :
    slots (n+1) r = slots n r + slots n r + slots n (r-1) := by
  unfold slots
  by_cases hr : r ≤ n+1
  · have extra : slots n (r-1) = ∑ j ∈ range (n+1-r+1), 2^j * n.choose j := by
      unfold slots
      cases r with
      | zero => rw [Nat.zero_sub, Nat.sub_zero, sum_range_succ _ (n+1)]
                simp [Nat.choose_eq_zero_of_lt]
      | succ r => rw [show n+1-(r+1-1) = n+1-(r+1)+1 by omega]
    unfold slots at extra
    rw [extra, show n+1+1-r = n+1-r+1 by omega]
    rw [sum_range_succ', sum_range_succ' (fun j => 2^j * n.choose j)]
    simp_rw [Nat.choose_succ_succ, mul_add, sum_add_distrib]
    simp only [pow_succ, Nat.choose_zero_right, pow_zero, mul_one]
    simp_rw [mul_right_comm _ 2, ← sum_mul]
    ring
  · rw [show n+1+1-r = 0 by omega, show n+1-r = 0 by omega,
        show n+1-(r-1) = 0 by omega]
    simp

variable {E F : Type} [AddCommGroup E] [Module ℝ E] [AddCommGroup F] [Module ℝ F]

/-- Exact one-sided affine expansion on every ray. The radius may depend on the ray. -/
def Along (f : E → ℝ) (x : E) (g : E → ℝ) : Prop :=
  ∀ v : E, ∃ δ : ℝ, 0 < δ ∧ ∀ t : ℝ, 0 < t → t < δ →
    f (t • v + x) = t * g v + f x

theorem Along.unique {f g h : E → ℝ} {x : E} (p : Along f x g) (q : Along f x h) :
    g = h := by
  funext v
  obtain ⟨e, he, h₁⟩ := p v
  obtain ⟨d, hd, h₂⟩ := q v
  have hp : 0 < min e d / 2 := by positivity
  have lt := lt_min_iff.mp (half_lt_self (lt_min he hd))
  exact mul_left_cancel₀ hp.ne' (add_right_cancel ((h₁ _ hp lt.1).symm.trans (h₂ _ hp lt.2)))

private theorem aff (a : E →ᵃ[ℝ] F) (x v : E) (t : ℝ) :
    a (t • v + x) = t • a.linear v + a x := by
  simpa using a.map_vadd x (t • v)

private theorem stable (a b : ℝ) (h : 0 < a) :
    ∃ δ : ℝ, 0 < δ ∧ ∀ t : ℝ, 0 < t → t < δ → 0 < t * b + a := by
  refine ⟨a / (|b| + 1), by positivity, fun t ht lt => ?_⟩
  have hh := (lt_div_iff₀ (by positivity : 0 < |b| + 1)).mp lt
  nlinarith [mul_le_mul_of_nonneg_left (neg_le_abs b) ht.le]

private theorem append {a q : E → ℝ} {f g : E × ℝ → ℝ} {x : E}
    (h : Along f (x, a x) g) (hp : Along a x q) :
    Along (fun v => f (v, a v)) x (fun v => g (v, q v)) := by
  intro v
  obtain ⟨e, he, h₁⟩ := h (v, q v)
  obtain ⟨d, hd, h₂⟩ := hp v
  refine ⟨min e d, lt_min he hd, fun t ht lt => ?_⟩
  dsimp only
  rw [h₂ _ ht (lt_min_iff.mp lt).2]
  exact h₁ _ ht (lt_min_iff.mp lt).1

private theorem affine_step (a : E →ᵃ[ℝ] ℝ) (x : E) : Along a x a.linear :=
  fun v => ⟨1, one_pos, fun t _ _ => aff a x v t⟩

private theorem positive (a : E →ᵃ[ℝ] ℝ) (x : E) (h : 0 < a x) :
    Along (fun y => max (a y) 0) x a.linear := by
  intro v
  obtain ⟨δ, he, H⟩ := stable _ (a.linear v) h
  refine ⟨δ, he, fun t ht lt => ?_⟩
  dsimp only
  rw [aff, smul_eq_mul, max_eq_left (H t ht lt).le, max_eq_left h.le]

private theorem negative (a : E →ᵃ[ℝ] ℝ) (x : E) (h : a x < 0) :
    Along (fun y => max (a y) 0) x (fun _ => 0) := by
  intro v
  obtain ⟨δ, he, H⟩ := stable _ (-a.linear v) (neg_pos.mpr h)
  refine ⟨δ, he, fun t ht lt => ?_⟩
  dsimp only
  rw [aff, smul_eq_mul, max_eq_right (by linarith [H t ht lt] : t * a.linear v + a x ≤ 0),
    max_eq_right h.le, mul_zero, add_zero]

private theorem tied (a : E →ᵃ[ℝ] ℝ) (x : E) (h : a x = 0) :
    Along (fun y => max (a y) 0) x (fun y => max (a.linear y) 0) := by
  intro v
  refine ⟨1, one_pos, fun t ht _ => ?_⟩
  dsimp only
  rw [aff, smul_eq_mul, h, mul_max_of_nonneg _ _ ht.le, mul_zero, max_self, add_zero, add_zero]

/-- Each derivative along all directions simultaneously is computable by
    a residual circuit, and all such derivatives with at least r surviving
    gates lie in a common finite set. No sign or nondegeneracy assumption. -/
theorem derivatives {f : E → ℝ} {n : ℕ} (p : Uses f n) (r : ℕ) :
    ∃ S : Finset (E → ℝ), S.card ≤ slots n r ∧
      ∀ x, ∃ (g : E → ℝ) (k : ℕ), Along f x g ∧ Uses g k ∧ k ≤ n ∧ (r ≤ k → g ∈ S) := by
  classical
  induction p generalizing r with
  | @output E _ _ a =>
    refine ⟨if r = 0 then {⇑a.linear} else ∅, ?_, fun x =>
      ⟨_, 0, affine_step a x, Uses.output a.linear.toAffineMap, le_rfl, ?_⟩⟩
    · by_cases hr : r = 0
      · simp [hr, slots]
      · simp [hr]
    · intro h
      simp [show r = 0 by omega]
  | @wire E F _ _ _ _ f n a _ ih =>
    obtain ⟨S, hS, hx⟩ := ih r
    refine ⟨S.image (fun g v => g (a.linear v)), card_image_le.trans hS, fun x => ?_⟩
    obtain ⟨g, k, h, u, hk, hg⟩ := hx (a x)
    refine ⟨_, k, ?_, Uses.wire a.linear.toAffineMap u, hk,
      fun hr => mem_image.mpr ⟨g, hg hr, rfl⟩⟩
    intro v
    obtain ⟨δ, he, hδ⟩ := h (a.linear v)
    refine ⟨δ, he, fun t ht lt => ?_⟩
    dsimp only
    rw [aff]
    exact hδ t ht lt
  | @gate E _ _ f n a _ ih =>
    obtain ⟨S, hS, hx⟩ := ih r
    obtain ⟨U, hU, hy⟩ := ih (r-1)
    let off := fun (g : E × ℝ → ℝ) (v : E) => g (v, 0)
    let on := fun (g : E × ℝ → ℝ) (v : E) => g (v, a.linear v)
    let keep := fun (g : E × ℝ → ℝ) (v : E) => g (v, max (a.linear v) 0)
    refine ⟨S.image off ∪ S.image on ∪ U.image keep, ?_, fun x => ?_⟩
    · rw [slots_step]
      exact (card_union_le _ _).trans (Nat.add_le_add
        ((card_union_le _ _).trans (Nat.add_le_add (card_image_le.trans hS)
          (card_image_le.trans hS))) (card_image_le.trans hU))
    rcases lt_trichotomy (a x) 0 with h | h | h
    · obtain ⟨g, k, h₁, u, hk, hg⟩ := hx (x, max (a x) 0)
      refine ⟨off g, k, append h₁ (negative a x h), ?_, by omega, fun hr =>
        mem_union_left _ (mem_union_left _ (mem_image.mpr ⟨g, hg hr, rfl⟩))⟩
      exact Uses.wire ((LinearMap.id (R := ℝ) (M := E)).prod
        (0 : E →ₗ[ℝ] ℝ)).toAffineMap u
    · obtain ⟨g, k, h₁, u, hk, hg⟩ := hy (x, max (a x) 0)
      exact ⟨keep g, k+1, append h₁ (tied a x h), Uses.gate a.linear.toAffineMap u,
        by omega, fun hr => mem_union_right _ (mem_image.mpr ⟨g, hg (by omega), rfl⟩)⟩
    · obtain ⟨g, k, h₁, u, hk, hg⟩ := hx (x, max (a x) 0)
      refine ⟨on g, k, append h₁ (positive a x h), ?_, by omega, fun hr =>
        mem_union_left _ (mem_union_right _ (mem_image.mpr ⟨g, hg hr, rfl⟩))⟩
      exact Uses.wire ((LinearMap.id (R := ℝ) (M := E)).prod a.linear).toAffineMap u

theorem pad {f : E → ℝ} {k n : ℕ} (p : Uses f k) (h : k ≤ n) : Uses f n := by
  induction n, h using Nat.le_induction with
  | base => exact p
  | succ n _ ih =>
    exact Uses.gate (0 : E →ᵃ[ℝ] ℝ)
      (Uses.wire (LinearMap.fst ℝ E ℝ).toAffineMap ih)

theorem restrict {f g : E → ℝ} {n : ℕ} {x : E}
    (p : Uses f n) (hq : Along f x g) : Uses g n := by
  obtain ⟨_, _, h⟩ := derivatives p 0
  obtain ⟨q, _, h₁, u, hk, _⟩ := h x
  rw [hq.unique h₁]
  exact pad u hk

/-- A finite family of distinct derivatives, each requiring r gates. -/
theorem charge {I : Type} [Fintype I] {f : E → ℝ} {n r : ℕ}
    (p : Uses f n) (x : I → E) (g : I → E → ℝ)
    (deriv : ∀ i, Along f (x i) (g i)) (inj : Function.Injective g)
    (hard : ∀ i k, Uses (g i) k → r ≤ k) :
    Fintype.card I ≤ ∑ j ∈ range (n+1-r), 2^j * n.choose j := by
  classical
  obtain ⟨S, hS, hx⟩ := derivatives p r
  have hs : univ.image g ⊆ S := by
    intro v hv
    obtain ⟨i, _, rfl⟩ := mem_image.mp hv
    obtain ⟨q, k, h, u, _, hq⟩ := hx (x i)
    have e := (deriv i).unique h
    rw [← e] at u hq
    exact hq (hard i k u)
  have hle := (card_le_card hs).trans hS
  rw [card_image_of_injective _ inj, card_univ] at hle
  exact hle

/-- An attained upper envelope of finitely many linear functionals. -/
def Supports (s : Finset (E →ₗ[ℝ] ℝ)) (f : E → ℝ) : Prop :=
  ∀ x, (∀ l ∈ s, l x ≤ f x) ∧ ∃ l ∈ s, l x = f x

/-- Restrict an envelope to all maximizers, keeping every tie. -/
theorem expose {f g : E → ℝ} {s u : Finset (E →ₗ[ℝ] ℝ)} {x : E}
    (primary : Supports s f) (face : Supports u g)
    (active : ∀ l, l ∈ u ↔ l ∈ s ∧ l x = f x) : Along f x g := by
  classical
  intro v
  have step (l : E →ₗ[ℝ] ℝ) (hl : l ∈ s) :
      ∃ δ : ℝ, 0 < δ ∧ ∀ t : ℝ, 0 < t → t < δ → l (t • v + x) ≤ t * g v + f x := by
    rcases (primary x).1 l hl |>.eq_or_lt with h | h
    · have h₁ := (face v).1 l ((active l).mpr ⟨hl, h⟩)
      refine ⟨1, one_pos, fun t ht _ => ?_⟩
      rw [map_add, map_smul, smul_eq_mul, h]
      exact add_le_add_right (mul_le_mul_of_nonneg_left h₁ ht.le) _
    obtain ⟨δ, hd, hh⟩ := stable _ (g v - l v) (sub_pos.mpr h)
    refine ⟨δ, hd, fun t ht lt => ?_⟩
    rw [map_add, map_smul, smul_eq_mul]
    linarith only [hh t ht lt]
  have all (w : Finset (E →ₗ[ℝ] ℝ)) (hw : w ⊆ s) :
      ∃ δ : ℝ, 0 < δ ∧ ∀ t : ℝ, 0 < t → t < δ →
        ∀ l ∈ w, l (t • v + x) ≤ t * g v + f x := by
    induction w using Finset.induction_on with
    | empty => exact ⟨1, one_pos, by simp⟩
    | insert l w _ ih =>
      obtain ⟨d, hd, h₁⟩ := step l (hw (mem_insert_self _ _))
      obtain ⟨e, he, h₂⟩ := ih (Subset.trans (subset_insert _ _) hw)
      refine ⟨min d e, lt_min hd he, fun t ht lt j hj => ?_⟩
      rcases mem_insert.mp hj with rfl | hm
      · exact h₁ t ht (lt_min_iff.mp lt).1
      exact h₂ t ht (lt_min_iff.mp lt).2 j hm
  obtain ⟨δ, he, upper⟩ := all s (Subset.refl _)
  refine ⟨δ, he, fun t ht lt => le_antisymm ?_ ?_⟩
  · obtain ⟨l, hl, eq⟩ := (primary (t • v + x)).2
    rw [← eq]
    exact upper t ht lt l hl
  · obtain ⟨l, hl, eq⟩ := (face v).2
    obtain ⟨hm, heq⟩ := (active l).mp hl
    have h := (primary (t • v + x)).1 l hm
    rwa [map_add, map_smul, smul_eq_mul, eq, heq] at h

#print axioms expose

#print axioms restrict
#print axioms charge

end Scenario
end
