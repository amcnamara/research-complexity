import Std

/- Finite accounting used in gates.md. Lists may contain repetitions.
   The laws of the samples and masks can therefore be given by counts.
   The sample-space estimates are hypotheses where indicated. -/
namespace Copy

variable {α β : Type}

def total (xs : List α) (f : α → Nat) := (xs.map f).sum

theorem scale (xs : List α) (c : Nat) (f : α → Nat) :
    total xs (fun x => c * f x) = c * total xs f := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih => simp [total] at ih; simp [total, ih, Nat.mul_add]

theorem flat (xs : List α) (c : Nat) : total xs (fun _ => c) = xs.length * c := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih => simp [total] at ih; simp [total, ih, Nat.succ_mul, Nat.add_comm]

theorem plus (xs : List α) (f g : α → Nat) :
    total xs (fun x => f x + g x) = total xs f + total xs g := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih =>
    simp [total] at ih
    simp only [total, List.map_cons, List.sum_cons, ih]
    omega

theorem compareTotal (xs : List α) {f g : α → Nat} (h : ∀ x, f x ≤ g x) :
    total xs f ≤ total xs g := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih => exact Nat.add_le_add (h x) ih

theorem switch (xs : List α) (ys : List β) (f : α → β → Nat) :
    total xs (fun x => total ys (f x)) =
      total ys (fun y => total xs (fun x => f x y)) := by
  induction xs with
  | nil => change 0 = total ys (fun _ => 0); simp [flat]
  | cons x xs ih =>
    change total ys (f x) + total xs (fun z => total ys (f z)) =
      total ys (fun y => f x y + total xs (fun z => f z y))
    rw [plus, ih]

/-- 2^B times the probability that a fair mask misses an already
    exposed union. Only paths with union size below B are counted. -/
def mass (B u : Nat) := if u < B then 2^(B-u) else 0

def stays (u v : Nat) := if v = u then 1 else 0

theorem halving (B u v : Nat) (inc : u ≤ v) :
    2 * mass B v ≤ mass B u + mass B u * stays u v := by
  by_cases e : v = u
  · subst v; simp [stays]; omega
  by_cases b : v < B
  · have hu : u < B := by omega
    simp only [mass, if_pos b, if_pos hu, stays, if_neg e, Nat.mul_zero, Nat.add_zero]
    rw [Nat.mul_comm, ← Nat.pow_succ]
    exact Nat.pow_le_pow_right (by decide) (by omega)
  · simp [mass, b]

variable (xs : List α) (B : Nat) (step : β → α → β) (size : β → Nat)

/-- The only combinatorial inputs here are growth of the union
    and containment bound (10) on every small union. -/
def Rare := ∀ s, size s < B →
  16 * total xs (fun x => stays (size s) (size (step s x))) ≤ xs.length

theorem shrink (grow : ∀ s x, size s ≤ size (step s x))
    (rare : Rare xs B step size) (s : β) :
    32 * total xs (fun x => mass B (size (step s x))) ≤
    17 * xs.length * mass B (size s) := by
  have h := compareTotal xs (fun x => halving B _ _ (grow s x))
  rw [scale, plus, flat, scale] at h
  by_cases hB : size s < B
  · have t := Nat.mul_le_mul_left (mass B (size s)) (rare s hB)
    rw [Nat.mul_left_comm, Nat.mul_comm _ xs.length] at t
    rw [Nat.mul_assoc]
    omega
  · have m : mass B (size s) = 0 := if_neg hB
    rw [m, Nat.mul_zero, Nat.zero_mul] at h
    omega

def words : Nat → β → Nat
  | 0, s => mass B (size s)
  | n+1, s => total xs (fun x => words n (step s x))

theorem moment (grow : ∀ s x, size s ≤ size (step s x))
    (rare : Rare xs B step size) (n : Nat) (s : β) :
    32^n * words xs B step size n s ≤
    (17 * xs.length)^n * mass B (size s) := by
  induction n generalizing s with
  | zero => simp [words]
  | succ n ih =>
    have h := compareTotal xs (fun x => ih (step s x))
    rw [scale, scale] at h
    have j := Nat.mul_le_mul_left 32 h
    rw [Nat.mul_left_comm 32 ((17 * xs.length)^n)] at j
    have k := Nat.mul_le_mul_left ((17 * xs.length)^n)
      (shrink xs B step size grow rare s)
    rw [Nat.pow_succ, Nat.mul_comm (32^n), Nat.mul_assoc, words,
        Nat.pow_succ, Nat.mul_assoc]
    exact Nat.le_trans j k

/-- For each rejected N, at least 1/K of the masks give a good miss.
    For each fixed mask, at most 1/(K*R) of samples do so.
    In the proof K = 2^B and R = 2^(127*B). -/
theorem rejection (ns : List α) (js : List β) (K R : Nat)
    (bad : α → Nat) (joint : α → β → Nat) (nonempty : 0 < js.length)
    (lower : ∀ x, js.length * bad x ≤ K * total js (joint x))
    (upper : ∀ y, (R*K) * total ns (fun x => joint x y) ≤ ns.length) :
    R * total ns bad ≤ ns.length := by
  have l := compareTotal ns lower
  rw [scale, scale, switch] at l
  have h := compareTotal js upper
  rw [scale, flat] at h
  have j := Nat.mul_le_mul_left R l
  rw [← Nat.mul_assoc R K, Nat.mul_left_comm R js.length] at j
  exact Nat.le_of_mul_le_mul_left (Nat.le_trans j h) nonempty

/-- Subtract the common baseline of active positions and clip at zero. -/
theorem shift {fixed yes no a d : Nat}
    (lo : a ≤ fixed + yes) (hi : fixed + no ≤ a + d) :
    a - fixed ≤ yes ∧ no ≤ a - fixed + d := by omega

/-- Set aside one occurrence of every distinct variable, as in item 2. -/
theorem replace {r s k d a : Nat} (few : r ≤ k) (many : k + d < s)
    (u v : Nat) : (a ≤ u + r → a - k ≤ u) ∧
      (a - k ≤ v → a + d < v + s) := by omega

/-- In the tradeoff proof use floor (union size / u) as the size
    in moment. Staying in one bin requires strictly fewer than u new ports. -/
theorem bucket {x y u : Nat} (hu : 0 < u) (h : y / u = x / u) :
    y < x + u := by
  have hx := Nat.div_add_mod x u
  have hy := Nat.div_add_mod y u
  rw [h] at hy
  have := Nat.mod_lt y hu
  omega

/-- Every extension inside the old positions together costs 'paid'.
    Each new position has a witness of size at most v. -/
theorem combine {u v L paid extra : Nat}
    (room : 2 * (u * v) ≤ L) (ok : 2 * paid ≤ L) (few : extra < u) :
    paid + extra * v ≤ L := by
  have := Nat.mul_le_mul_right v (Nat.le_of_lt few)
  omega

/-- The switch of conditioning in tradeoff.md. For each promoted term t,
    P t is the current function *before* promoting t. On a false positive,
    t is the first term present at the union. If it is also present at the
    first mask, that mask suffices to select it. The value on the second
    mask joined with t must have been zero before the promotion. -/
theorem firstTerm (pre post : List α) (t : α)
    (present union : α → Bool) (P : α → β → Prop) (small big : β)
    (inside : ∀ x, present x = true → union x = true)
    (earlier : ∀ x ∈ pre, union x = false) (hit : present t = true)
    (mono : ∀ x, P x small → P x big) (miss : ¬ P t big) :
    (pre ++ t :: post).find? present = some t ∧ ¬ P t small := by
  refine ⟨?_, fun hs => miss (mono t hs)⟩
  induction pre with
  | nil => simp [hit]
  | cons x xs ih =>
    have e : present x = false := by
      cases hx : present x with
      | false => rfl
      | true =>
        have h := inside x hx
        rw [earlier x (by simp)] at h
        contradiction
    simp [e, ih (fun z hz => earlier z (by simp [hz]))]

#print axioms moment
#print axioms rejection
#print axioms shift
#print axioms replace
#print axioms bucket
#print axioms combine
#print axioms firstTerm

end Copy
