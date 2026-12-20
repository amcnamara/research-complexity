import Std

/-! The blank bit is true on an erasure. The decoder sees only an optional
letter and its decoded auxiliary. Every valid auxiliary induces a bijection
from masks to valid outputs, without conditioning on decoding success. -/

namespace Coins

abbrev Letter := Fin 3

def observed (x : Letter) (blank : Bool) : Option Letter :=
  if blank then none else some x

def output (y : Option Letter) (u : Letter) : Letter :=
  match y with
  | none => u
  | some a => ⟨(3 - (a.val + u.val) % 3) % 3, by omega⟩

theorem validLetter : ∀ (x u : Letter) (b : Bool), u ≠ x →
    output (observed x b) u ≠ x := by decide

theorem recoverBit : ∀ (x u : Letter) (b : Bool), u ≠ x →
    decide (output (observed x b) u = u) = b := by decide

theorem recoverLetter : ∀ (x u z : Letter), u ≠ x → z ≠ x →
    output (observed x (decide (z = u))) u = z := by decide

variable {n : Nat}
abbrev Word (n : Nat) := Fin n → Letter

def valid (x u : Word n) : Prop := ∀ i, u i ≠ x i

def report (x u : Word n) (b : Fin n → Bool) : Word n :=
  fun i => output (observed (x i) (b i)) (u i)

theorem maskBijection (x u : Word n) (hu : valid x u) :
    (∀ b, valid x (report x u b)) ∧
    (∀ z, valid x z → ∃ b, report x u b = z ∧
      ∀ c, report x u c = z → c = b) := by
  constructor
  · exact fun b i => validLetter _ _ _ (hu i)
  · intro z hz
    refine ⟨fun i => decide (z i = u i), ?_, ?_⟩
    · exact funext fun i => recoverLetter _ _ _ (hu i) (hz i)
    · intro c hc
      subst z
      exact funext fun i => (recoverBit _ _ _ (hu i)).symm

#print axioms maskBijection
end Coins
