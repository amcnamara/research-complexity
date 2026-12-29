import Mathlib.Data.Nat.Basic
import Mathlib.Order.Monotone.Basic
import Mathlib.Logic.Relation

namespace Terminal

/-- If an odd path connects the ports, their required bits disagree. -/
theorem reached {I : Type} (R : I → I → Prop) (v : I → Bool)
    (live : ∀ x y, R x y → v x = v y)
    {x y : I} (g : Relation.ReflTransGen R x y) :
    v x = v y := by
  induction g with
  | refl => rfl
  | tail _ h ih => exact ih.trans (live _ _ h)

/-- Positive terminal retraction, separately at every exterior port. -/
def pin (lo hi d : Bool) := lo || (hi && d)

theorem pin_order (lo hi a b : Bool) (h : a ≤ b) :
    pin lo hi a ≤ pin lo hi b := by
  cases a <;> cases b <;> cases lo <;> cases hi <;> simp_all [pin]

theorem pin_value (lo hi d : Bool) (h : lo ≤ hi) :
    pin lo hi d = if d then hi else lo := by
  cases lo <;> cases hi <;> cases d <;> simp_all [pin]
  exact absurd h (by decide)

/-- A retraction cannot increase the changes observed along any
particular chain if the chain after substitution is counted jointly. -/
noncomputable def changes {α : Type} (v : ℕ → α) (n : ℕ) : ℕ :=
  match n with
  | 0 => 0
  | m+1 => by
    classical
    exact changes v m + if v m = v (m+1) then 0 else 1

theorem image_bound {α β γ : Type} [Preorder α] [Preorder β]
    (F : α → β) (mono : Monotone F) (W : β → γ) (H : ℕ)
    (bound : ∀ y : ℕ → β, Monotone y → ∀ n, changes (W ∘ y) n ≤ H)
    (x : ℕ → α) (hx : Monotone x) (n : ℕ) :
    changes ((W ∘ F) ∘ x) n ≤ H :=
  bound (F ∘ x) (mono.comp hx) n

/-- A strict subset of the true flags cannot win a maximum. -/
theorem priority (M i j x y : ℕ) (small : x < 2*M) (early : i < j) :
    2*M*i + x < 2*M*j + y := by
  have h := Nat.mul_le_mul_left (2*M) (show i+1 ≤ j by omega)
  rw [Nat.mul_succ] at h
  omega

/-- Strict changes consume room in a short potential even when
the actual values of the scalar jump over unused levels. -/
theorem charge (p q a b : ℕ) (inc : p ≤ q)
    (bit : a ≤ 1) (same : p = q → a < b) :
    2*p + a < 2*q + b := by omega

theorem ceiling (r q n m c t k i h : ℕ)
    (a : r+q+1 ≤ c) (b : t < n) (d : k+c < m)
    (e : i ≤ r) (f : h ≤ q) :
    t+k+i+h+2 ≤ n+m ∧ 2*(t+k+i+h)+2+3 ≤ 2*(n+m) := by omega

/-- On the order with a distinguished scope the active bin
is forced by the residual slack. -/
theorem bin (a j b u l z : ℕ) (low : j ≤ b)
    (guard : l ≤ a*j+u) (hi : a*b+u ≤ z) (width : z < l+a) :
    j = b := by
  by_contra h
  have r := Nat.mul_le_mul_left a (show j+1 ≤ b by omega)
  rw [Nat.mul_succ] at r
  omega

/-- Separated translates, even with a different inner range at each step. -/
theorem separated (l r r' gap : ℕ) (a : r ≤ l+gap)
    (c : r'+gap < r) : r' < l := by omega

#print axioms reached
#print axioms pin_order
#print axioms pin_value
#print axioms image_bound
#print axioms priority
#print axioms charge
#print axioms ceiling
#print axioms bin
#print axioms separated
end Terminal
