import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace BlockFeedback

/-- One representative per projected pattern plus any vector supported
inside the removed groups gives distinct full words. -/
theorem fibers {A B C D : Type*} [Fintype A] [Fintype B] [Fintype C]
    [AddCommGroup D]
    (rep : A → D) (inside : B → D) (word : C → D)
    (store : A → B → C) (view : D → A)
    (enc : ∀ i j, word (store i j) = rep i + inside j)
    (read : ∀ i j, view (rep i + inside j) = i)
    (un : Function.Injective inside) :
    Fintype.card A * Fintype.card B ≤ Fintype.card C := by
  let f : A × B → C := fun p => store p.1 p.2
  have hf : Function.Injective f := by
    rintro ⟨i,j⟩ ⟨k,l⟩ h
    have hw : word (store i j) = word (store k l) := congrArg word h
    rw [enc, enc] at hw
    have hi := congrArg view hw
    rw [read,read] at hi
    subst k
    have hj := un (add_left_cancel hw)
    subst l
    rfl
  simpa only [Fintype.card_prod] using Fintype.card_le_of_injective f hf

theorem shortening (rE rES d e t : ℝ)
    (maximal : rES - d*(e+t) ≤ rE-d*e) : rES-rE ≤ d*t := by
  linarith

theorem exponent (q m g b t : ℝ)
    (hq : 0 ≤ q) (ht : 0 ≤ t)
    (good : g ≥ t-t/8-b) (bad : b ≤ t/16)
    (mean : m ≥ g*q/2) :
    m - 4*q*b ≥ q*t/8 := by
  nlinarith [mul_le_mul_of_nonneg_right good hq, mul_le_mul_of_nonneg_right bad hq]

theorem onebit (q : ℝ) (hq : 0 ≤ q) (hs : q ≤ 1/2) :
    2*q+(1-q)*(1-2*q) ≤ 1 := by nlinarith

theorem missing (w N t wrong outside : ℝ)
    (weight : N/4 ≤ w) (miss : w/4 ≤ t)
    (err : wrong ≤ w/128) (exc : outside ≤ N/128) :
    N/16 ≤ t ∧ wrong ≤ t/32 ∧ outside ≤ t/8 := by
  constructor
  · linarith
  constructor <;> linarith

#print axioms fibers
#print axioms shortening
#print axioms exponent
#print axioms onebit
#print axioms missing
end BlockFeedback
