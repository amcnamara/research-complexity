import Std

/- A list of possible draws, including multiplicities. Histories are newest
   first. The rule for scoring a draw sees the history before that draw.
   The event counted at a leaf may depend on the entire path. -/
namespace SuffixTrials
variable {α : Type}

def total (xs : List α) (f : α → Nat) := (xs.map f).sum

def paths (xs : List α) (event : List α → Bool) : Nat → List α → Nat
  | 0, p => if event p then 1 else 0
  | n+1, p => total xs fun x => paths xs event n (x :: p)

def hits (rule : List α → α → Bool) : List α → Nat
  | [] => 0
  | x :: p => hits rule p + if rule p x then 1 else 0

theorem constant (xs : List α) (f : α → Nat) (c : Nat) (h : ∀ x, f x = c) :
    total xs f = c * xs.length := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih =>
    change f x + total xs f = _
    rw [h, ih, List.length_cons, Nat.mul_succ, Nat.add_comm]

theorem all_paths (xs : List α) (k : Nat) (p : List α) :
    paths xs (fun _ => true) k p = xs.length^k := by
  induction k generalizing p with
  | zero => simp [paths]
  | succ k ih =>
    rw [paths, Nat.pow_succ]
    exact constant xs _ _ (fun x => ih (x :: p))

-- Compare two weighted sums without any independence between successive hits.
theorem sum_bound (xs : List α) (f g : α → Nat) (a b : Nat)
    (h : ∀ x, f x * a ≤ g x * b) : total xs f * a ≤ total xs g * b := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih =>
    change (f x + total xs f) * a ≤ (g x + total xs g) * b
    rw [Nat.add_mul, Nat.add_mul]
    exact Nat.add_le_add (h x) ih

def weight (q : Nat) (h : α → Bool) (x : α) := if h x then q else 1

theorem branch (xs : List α) (q : Nat) (h : α → Bool) :
    total xs (weight (q+1) h) = xs.length + q * (xs.filter h).length := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih =>
    change weight (q+1) h x + total xs _ = _
    rw [ih]
    cases he : h x <;> simp [weight, he, Nat.mul_succ] <;> omega

-- q+1 is the base. b clears any denominator in the one-step moment bound.
theorem tail (xs : List α) (rule : List α → α → Bool) (event : List α → Bool)
    (q b a k t : Nat)
    (cap : ∀ p, (xs.length + q * (xs.filter (rule p)).length) * b ≤ a)
    (paid : ∀ p : List α, p.length = k → event p = true → t ≤ hits rule p) :
    paths xs event k [] * b^k * (q+1)^t ≤ a^k := by
  suffices aux : ∀ n (p : List α), p.length + n = k →
      paths xs event n p * b^n * (q+1)^t ≤ a^n * (q+1)^(hits rule p) by
    simpa [hits] using aux k [] (by simp)
  intro n
  induction n with
  | zero =>
    intro p hp
    cases he : event p
    · simp [paths, he]
    · simpa [paths, he] using Nat.pow_le_pow_right (Nat.succ_pos q) (paid p hp he)
  | succ n ih =>
    intro p hp
    let f := fun x => paths xs event n (x :: p)
    let g := weight (q+1) (rule p)
    let c := a^n * (q+1)^(hits rule p)
    have point (x : α) : f x * (b^n * (q+1)^t) ≤ g x * c := by
      have h := ih (x :: p) (by simp; omega)
      rw [hits, Nat.pow_add] at h
      unfold f g c
      rw [← Nat.mul_assoc, Nat.mul_comm (weight _ _ _), Nat.mul_assoc (a^n)]
      cases he : rule p x <;> simpa [weight, he] using h
    have hc : total xs g * b ≤ a := by rw [branch]; exact cap p
    calc
      _ = total xs f * (b^n * (q+1)^t) * b := by
        rw [paths, Nat.pow_succ]; unfold f; ac_rfl
      _ ≤ total xs g * c * b := Nat.mul_le_mul_right b (sum_bound xs f g _ c point)
      _ = total xs g * b * c := by ac_rfl
      _ ≤ a * c := Nat.mul_le_mul_right c hc
      _ = _ := by unfold c; rw [Nat.pow_succ]; ac_rfl

-- Conditional success probability at most 1/4 per request. No real square roots.
theorem requests (xs : List α) (rule : List α → α → Bool) (event : List α → Bool)
    (k : Nat) (cap : ∀ p, 4 * (xs.filter (rule p)).length ≤ xs.length)
    (paid : ∀ p : List α, p.length = k → event p = true → k ≤ 2 * hits rule p) :
    (paths xs event k [])^2 * 4^k ≤ 3^k * (xs.length^k)^2 := by
  let t := (k+1)/2
  have h := tail xs rule event 2 2 (3*xs.length) k t
    (fun p => by have := cap p; omega)
    (fun p hp he => by have := paid p hp he; unfold t; omega)
  have hh := Nat.pow_le_pow_left h 2
  have lo : 3^k ≤ (3^t)^2 := by
    rw [← Nat.pow_mul]
    exact Nat.pow_le_pow_right (by decide) (by unfold t; omega)
  have e : (2^k)^2 = 4^k := by rw [← Nat.pow_mul, Nat.mul_comm, Nat.pow_mul]
  apply Nat.le_of_mul_le_mul_right _ (Nat.pow_pos (by decide : 0 < 3) (n := k))
  calc
    _ ≤ (paths xs event k [])^2 * 4^k * (3^t)^2 := Nat.mul_le_mul_left _ lo
    _ = (paths xs event k [] * 2^k * 3^t)^2 := by rw [Nat.mul_pow, Nat.mul_pow, e]
    _ ≤ ((3 * xs.length)^k)^2 := hh
    _ = _ := by rw [Nat.mul_pow, Nat.mul_pow, Nat.pow_two (3^k)]; ac_rfl

-- Apply the same bound to a fixed list tested against d independent uniform
-- row values. The small list condition is (base-1) * list size ≤ alphabet size.
theorem dictionaries (xs : List α) (test : α → Bool) (event : List α → Bool)
    (q d : Nat) (small : q * (xs.filter test).length ≤ xs.length)
    (many : ∀ p : List α, p.length = d → event p = true →
      d ≤ 4 * hits (fun _ => test) p) :
    paths xs event d [] * (q+1)^((d+3)/4) ≤ 2^d * xs.length^d := by
  have h := tail xs (fun _ => test) event q 1 (2*xs.length) d ((d+3)/4)
    (fun _ => by change (xs.length + q * (xs.filter test).length) * 1 ≤ _; omega)
    (fun p hp he => by have := many p hp he; omega)
  simpa [Nat.mul_pow] using h

#print axioms all_paths
#print axioms requests
#print axioms dictionaries
end SuffixTrials
