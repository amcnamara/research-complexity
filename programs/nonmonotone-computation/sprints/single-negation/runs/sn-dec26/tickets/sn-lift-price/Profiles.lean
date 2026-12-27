import Std

namespace BatchProof

variable {X Y Z Q : Type}

def reply (t : X → Y → Z → Prop) (x : X → Prop) (y : Y → Prop) (z : Z) : Prop :=
  ∃ i j, t i j z ∧ x i ∧ y j

def partialLeft (t : X → Y → Z → Prop) (x : X → Prop) (j : Y) (z : Z) : Prop :=
  ∃ i, t i j z ∧ x i

theorem fixLeft (t : X → Y → Z → Prop) (x : X → Prop) (y : Y → Prop) (z : Z) :
    reply t x y z ↔ ∃ j, partialLeft t x j z ∧ y j := by
  constructor
  · rintro ⟨i, j, h, a, b⟩
    exact ⟨j, ⟨i, h, a⟩, b⟩
  · rintro ⟨j, ⟨i, h, a⟩, b⟩
    exact ⟨i, j, h, a, b⟩

theorem atHole (t : X → Y → Z → Prop) (y : Y → Prop) (queries : Z → Prop)
    (x : X → Prop) :
    (∃ k, queries k ∧ reply t x y k) ↔
    ∃ i, x i ∧ (∃ k j, queries k ∧ t i j k ∧ y j) := by
  constructor
  · rintro ⟨k, h, i, j, e, a, b⟩
    exact ⟨i, a, k, j, h, e, b⟩
  · rintro ⟨i, a, k, j, h, e, b⟩
    exact ⟨k, h, i, j, e, a, b⟩

theorem primeTest (prime : Q → Prop) (sets : X → Q → Prop) (useBit : X → Prop)
    (p : Q) (hp : prime p)
    (privatePoint : ∀ i, sets i p → (∀ q, sets i q → prime q) → ∀ q, prime q → sets i q) :
    (∀ q, prime q ↔ ∃ i, useBit i ∧ sets i q) ↔
    ((∀ i, useBit i → ∀ q, sets i q → prime q) ∧
      ∃ i, useBit i ∧ ∀ q, prime q → sets i q) := by
  constructor
  · intro e
    have inside : ∀ i, useBit i → ∀ q, sets i q → prime q :=
      fun i hi q hq => (e q).mpr ⟨i, hi, hq⟩
    obtain ⟨i, hi, h⟩ := (e p).mp hp
    exact ⟨inside, i, hi, privatePoint i h (inside i hi)⟩
  · rintro ⟨inc, i, hi, h⟩ q
    exact ⟨fun hq => ⟨i, hi, h q hq⟩, fun ⟨j, hj, e⟩ => inc j hj q e⟩

theorem returnCount (d m : Nat) :
    2 * (d / (2*m)) + ((d / m) % 2) = d / m := by
  rw [Nat.mul_comm 2 m, ← Nat.div_div_eq_div_mul]
  omega

theorem firstMoment (n : Nat) :
    n ≤ (if n = 1 then 1 else 0) + n * (n - 1) := by
  split
  · omega
  · by_cases h : 2 ≤ n
    · exact Nat.le_trans (Nat.le_mul_of_pos_right n (show 0 < n-1 by omega)) (by omega)
    · omega

#print axioms fixLeft
#print axioms atHole
#print axioms primeTest
#print axioms returnCount
#print axioms firstMoment
end BatchProof
