import Std

/-! Pack the selected bits of a coordinate from least to most significant.
The split point is computed from the two physical endpoint vertices.
These are the rise and endpoint hypotheses of the retained-walk argument. -/
namespace GridAudit

def pack : List Bool → Nat → Nat
  | [], _ => 0
  | false :: tail, n => pack tail (n / 2)
  | true :: tail, n => 2 * pack tail (n / 2) + n % 2

def used : List Bool → Nat
  | [] => 0
  | false :: tail => used tail
  | true :: tail => used tail + 1

theorem fits (bits : List Bool) (x : Nat) : pack bits x < 2 ^ used bits := by
  induction bits generalizing x with
  | nil => simp [pack, used]
  | cons flag tail ih =>
    have := ih (x / 2)
    cases flag <;> simp only [pack, used, Nat.pow_succ] <;> omega

theorem rise (bits : List Bool) (x : Nat) : pack bits (x+1) ≤ pack bits x + 1 := by
  induction bits generalizing x with
  | nil => simp [pack]
  | cons flag tail ih =>
    have h := ih (x / 2)
    by_cases same : (x+1)/2 = x/2
    · cases flag <;> simp only [pack, same] <;> omega
    · have carry : (x+1)/2 = x/2+1 := by omega
      cases flag <;> simp only [pack, carry] <;> omega

/-- Strip low bits until the endpoint quotients agree above the split,
then restore low ones on the left and low zeroes on the right. -/
def cut : Nat → Nat → Nat → Nat
  | 0, a, _ => a
  | n+1, a, b =>
    if a/2 = b/2 then a else 2 * cut n (a/2) (b/2) + 1

theorem connector (bits : List Bool) (a b : Nat) (ab : a < b) :
    let c := cut bits.length a b
    a ≤ c ∧ c < b ∧ pack bits a ≤ pack bits c ∧ pack bits (c+1) ≤ pack bits b := by
  induction bits generalizing a b with
  | nil => simp [cut, pack, ab]
  | cons flag tail ih =>
    simp only [List.length_cons, cut]
    by_cases same : a/2 = b/2
    · have eq : a+1 = b := by omega
      simp [same, ab, eq]
    · have step := ih (a/2) (b/2) (by omega)
      let d := cut tail.length (a/2) (b/2)
      change a/2 ≤ d ∧ d < b/2 ∧ pack tail (a/2) ≤ pack tail d ∧
        pack tail (d+1) ≤ pack tail (b/2) at step
      have left : (2*d+1)/2 = d := by omega
      have right : (2*d+1+1)/2 = d+1 := by omega
      rw [if_neg same]
      change a ≤ 2*d+1 ∧ 2*d+1 < b ∧ pack (flag :: tail) a ≤ pack (flag :: tail) (2*d+1) ∧
        pack (flag :: tail) (2*d+1+1) ≤ pack (flag :: tail) b
      cases flag <;> simp only [pack, left, right] <;> omega

#print axioms fits
#print axioms rise
#print axioms connector
end GridAudit
