import ExactSplit
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-!
The test factorization, its count and the fixed length packing equivalence
are the pinned exact results from sb-four-labels. Here the target may
depend on the supplier. Both the first hypothesis and the chain conclusion
carry weighted pointwise error with the public tape inside the maps.
-/
namespace PointwiseSplit

open FourLabels
noncomputable section

def Law {n : ℕ} (μ : Fin n → ℝ) : Prop :=
  (∀ i, 0 ≤ μ i) ∧ (∑ i, μ i) = 1

def Error {n : ℕ} (μ : Fin n → ℝ) (F : Fin n → Bool) (v : Bool) : ℝ :=
  ∑ i, if F i = v then 0 else μ i

variable {X Y Z : Type}

def First (P : X → Z → Prop) (Q : Y → Z → Prop)
    (f : X → Y → Z → Bool) (a : ℕ) (e : ℝ) : Prop :=
  ∃ (n : ℕ) (μ : Fin n → ℝ) (α : Fin n → X → Bits a)
      (d : Fin n → Bits a → Y → Z → Bool), Law μ ∧
    ∀ x y z, P x z → Q y z →
      Error μ (fun i => d i (α i x) y z) (f x y z) ≤ e

def Chain (P : X → Z → Prop) (Q : Y → Z → Prop)
    (f : X → Y → Z → Bool) (p q : ℕ) (e : ℝ) : Prop :=
  ∃ (n : ℕ) (μ : Fin n → ℝ) (A : Fin n → X → Bits p)
    (B : Fin n → Bits p → Y → Bits q) (D : Fin n → Bits q → Z → Bool),
    Law μ ∧ ∀ x y z, P x z → Q y z →
      Error μ (fun i => D i (B i (A i x) y) z) (f x y z) ≤ e

def One (P : X → Z → Prop) (V : Type) (a p q : ℕ) (e δ : ℝ) : Prop :=
  ∀ (Q : V → Z → Prop) (f : X → V → Z → Bool)
    (β : X → V → Bool) (D₂ : Bool → Z → Bool),
    (∃ x y z, P x z ∧ Q y z) →
    First P Q f a e →
    (∀ x y z, P x z → Q y z → f x y z = D₂ (β x y) z) →
    Chain P Q f p q δ

variable {P : X → Z → Prop} {Q : Y → Z → Prop}
    {f : X → Y → Z → Bool} {a p q : ℕ} {e δ : ℝ}

theorem transfer {L T : Type} [Fintype T] (β : X → Y → L) (D₂ : L → Z → Bool)
    (test : T → L → Bool) (pick : Z → T) (post : Z → Bool → Bool)
    (fac : ∀ z l, D₂ l z = post z (test (pick z) l))
    (live : ∃ x y z, P x z ∧ Q y z)
    (first : First P Q f a e)
    (second : ∀ x y z, P x z → Q y z → f x y z = D₂ (β x y) z)
    (one : One P (Y × T) a p q e δ) :
    Chain P Q f p (Fintype.card T * q) δ := by
  let Q' : Y × T → Z → Prop := fun v z => Q v.1 z ∧ v.2 = pick z
  let F : X → Y × T → Z → Bool := fun x v z => f x v.1 z
  have live' : ∃ x v z, P x z ∧ Q' v z := by
    obtain ⟨x, y, z, hp, hq⟩ := live
    exact ⟨x, (y, pick z), z, hp, hq, rfl⟩
  have first' : First P Q' F a e := by
    obtain ⟨n, μ, α, d, law, ok⟩ := first
    exact ⟨n, μ, α, (fun i m v z => d i m v.1 z), law,
      fun x v z hp hq => ok x v.1 z hp hq.1⟩
  have second' : ∀ x v z, P x z → Q' v z →
      F x v z = post z (test v.2 (β x v.1)) := by
    intro x v z hp hq
    exact (second x v.1 z hp hq.1).trans (by rw [fac, hq.2])
  obtain ⟨n, μ, A, B, D, law, ok⟩ :=
    one Q' F (fun x v => test v.2 (β x v.1)) (fun l z => post z l)
      live' first' second'
  refine ⟨n, μ, A, (fun i m y => pack T q (fun t => B i m (y, t))),
    (fun i b z => D i ((pack T q).symm b (pick z)) z), law, ?_⟩
  intro x y z hp hq
  simp only [Equiv.symm_apply_apply]
  exact ok x (y, pick z) z hp ⟨hq, rfl⟩

theorem four (β : X → Y → Option (Fin 3)) (D₂ : Option (Fin 3) → Z → Bool)
    (live : ∃ x y z, P x z ∧ Q y z)
    (first : First P Q f a e)
    (second : ∀ x y z, P x z → Q y z → f x y z = D₂ (β x y) z)
    (one : One P (Y × Tests (Fin 3)) a p q e δ) :
    Chain P Q f p (7*q) δ := by
  have hf := fun z : Z => factor (fun l => D₂ l z)
  let pick := fun z => Classical.choose (hf z)
  have hg : ∀ z, ∃ g : Bool → Bool, ∀ l, D₂ l z = g (evalTest (pick z) l) :=
    fun z => Classical.choose_spec (hf z)
  have h := transfer β D₂ evalTest pick (fun z => Classical.choose (hg z))
    (fun z => Classical.choose_spec (hg z)) live first second one
  rw [test_count, Fintype.card_fin] at h
  exact h

theorem sampling (l δ : ℝ) (lo : 27/64 ≤ l) (small : δ ≤ 1/16) :
    2/3 < l*(1-δ) + (1-l)/2 := by
  nlinarith only [lo, mul_le_mul_of_nonneg_left small (show 0 ≤ l by linarith)]

#print axioms transfer
#print axioms four
#print axioms sampling
end
end PointwiseSplit
