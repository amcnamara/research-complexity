import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.LinearAlgebra.Prod
import Mathlib.Algebra.Field.ZMod
import Mathlib.SetTheory.Cardinal.Finite
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! After choosing a complement to the hyperplane, the domain is H × F.
We take the public projection to be a uniform linear map to two bits. -/

noncomputable section
namespace Four

abbrev F := ZMod 2
abbrev Pair := F × F

variable {H B : Type*} [AddCommGroup H] [Module F H] [AddCommGroup B] [Module F B]

def extensions (V : H →ₗ[F] Pair) :=
  {A : (H × F) →ₗ[F] Pair // ∀ z, A (z, 0) = V z}

def byLast (V : H →ₗ[F] Pair) : Pair ≃ extensions V where
  toFun c := ⟨V.coprod ((LinearMap.id : F →ₗ[F] F).smulRight c), by
    intro z
    simp⟩
  invFun A := A.val (0, 1)
  left_inv c := by simp
  right_inv A := by
    apply Subtype.ext
    apply LinearMap.ext
    rintro ⟨z,t⟩
    change V z + t • A.val (0,1) = A.val (z,t)
    rw [← A.property z, ← map_smul, ← map_add]
    simp

lemma four : Nat.card Pair = 4 := by
  rw [Nat.card_prod, Nat.card_eq_fintype_card, ZMod.card]

theorem listSize (V : H →ₗ[F] Pair) : Nat.card (extensions V) = 4 := by
  rw [← Nat.card_congr (byLast V), four]

/-- For a false proposal, at most a quarter of the public projections make
the sender's projected map a member of the receiver's list. -/
theorem falseMembers [Finite B] (L W : H →ₗ[F] B) (bad : L ≠ W) :
    Nat.card {π : B →ₗ[F] Pair // π.comp L = π.comp W} * 4 ≤
      Nat.card (B →ₗ[F] Pair) := by
  letI : Finite (B →ₗ[F] Pair) :=
    Finite.of_injective (fun π : B →ₗ[F] Pair => (π : B → Pair))
      (fun _ _ h => LinearMap.ext (congrFun h))
  obtain ⟨z,hz⟩ : ∃ z, L z ≠ W z := not_forall.mp (fun h => bad (LinearMap.ext h))
  let d := L z - W z
  have hd : d ≠ 0 := sub_ne_zero.mpr hz
  obtain ⟨ℓ,hℓ⟩ : ∃ ℓ : Module.Dual F B, ℓ d ≠ 0 :=
    not_forall.mp fun h => hd ((Module.forall_dual_apply_eq_zero_iff F d).mp h)
  let Good := {π : B →ₗ[F] Pair // π.comp L = π.comp W}
  have kill (π : Good) : π.val d = 0 := by
    rw [show d = L z - W z from rfl, map_sub, sub_eq_zero]
    exact DFunLike.congr_fun π.property z
  let put (x : Good × Pair) := x.1.val + ℓ.smulRight x.2
  have inj : Function.Injective put := by
    rintro ⟨π,c⟩ ⟨σ,e⟩ h
    change π.val + ℓ.smulRight c = σ.val + ℓ.smulRight e at h
    have same := DFunLike.congr_fun h d
    simp only [LinearMap.add_apply, LinearMap.smulRight_apply, kill, zero_add] at same
    have hc : c = e := smul_right_injective Pair hℓ same
    subst e
    exact Prod.ext (Subtype.ext (add_right_cancel h)) rfl
  have h := Nat.card_le_card_of_injective put inj
  rw [Nat.card_prod, four] at h
  exact h

/-- Probability of reaching a count threshold from fresh independent samples.
The first argument after the bias counts draws and the second counts hits needed. -/
def tail (p : ℚ) : ℕ → ℕ → ℚ
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n+1, j+1 => p * tail p n j + (1-p) * tail p n (j+1)

def member : ℚ := 5 * (5/64) * tail (5/64) 3 0 + 3 * (13/64) * tail (13/64) 3 1
def outsider : ℚ := 5 * (5/64) * tail (5/64) 4 1 + 3 * (13/64) * tail (13/64) 4 2
def accept (p : ℚ) : ℚ := (31/32) * (p * member + (1-p) * outsider)

theorem trueRate : 2/3 < accept 1 := by
  norm_num [accept, member, outsider, tail]

theorem falseRate (p : ℚ) (hp : p ≤ 1/4) : accept p < 1/3 := by
  have h₁ : member = 11603827/16777216 := by norm_num [member, tail]
  have h₂ : outsider = 59487183/268435456 := by norm_num [outsider, tail]
  rw [accept, h₁, h₂]
  linarith

#print axioms listSize
#print axioms falseMembers
#print axioms trueRate
#print axioms falseRate
end Four
