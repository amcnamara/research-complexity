import Std

/- A descent has one frame per suspended trial, including the current
   one. At fixed choices the raw support of calls in the current row
   prefix includes the whole block of each valid reply, even on a hit.
   Centering removes the completed rows preceding this row. -/
namespace DepthBudget

structure Frame (K : Type) where
  key : K
  priorRows : List K
  sameRow : List K
  charge : Nat

variable {K : Type}

def after (centered : Bool) (cache : List K) (x : Frame K) : List K :=
  x.sameRow ++ (if centered then [] else x.priorRows) ++ cache

def fresh (centered : Bool) (cache : List K) : List (Frame K) → Prop
  | [] => True
  | x :: xs => x.key ∉ cache ∧ fresh centered (after centered cache x) xs

/-- Any initial segment can be entered with the chosen requesting rows
    first. Calls appearing only in omitted rows may now be misses. -/
theorem recenter (xs rest : List (Frame K)) (old new : List K)
    (sub : ∀ k ∈ new, k ∈ old) (h : fresh false old (xs ++ rest)) :
    fresh true new xs := by
  induction xs generalizing old new with
  | nil => trivial
  | cons x xs ih =>
    simp only [List.cons_append, fresh] at h
    refine ⟨fun a => h.1 (sub _ a), ih _ _ ?_ h.2⟩
    intro k hk
    simp [after] at hk ⊢
    rcases hk with a | b
    · exact Or.inl a
    · exact Or.inr (Or.inr (sub _ b))

/-- A complete verification may follow a centered prefix, then try
    the original name in the next frame under the fixed lower replies.
    It spends at least one bit per ancestor and at least that frame's
    charge. We use only this inequality on realizable probes. -/
def probes (cap : Nat) (cache : List K) (xs : List (Frame K)) : Prop :=
  ∀ p x s, xs = p ++ x :: s → fresh true cache (p ++ [x]) →
    p.length + x.charge ≤ cap

def mass (xs : List (Frame K)) := (xs.map Frame.charge).sum

theorem triangular (cap : Nat) (xs : List (Frame K))
    (pos : ∀ x ∈ xs, 1 ≤ x.charge)
    (each : ∀ p x s, xs = p ++ x :: s → p.length + x.charge ≤ cap) :
    xs.length ≤ cap ∧ 2 * mass xs ≤ cap * (cap + 1) := by
  induction xs generalizing cap with
  | nil => simp [mass]
  | cons x xs ih =>
    have first := each [] x xs rfl
    simp only [List.length_nil, Nat.zero_add] at first
    cases cap with
    | zero =>
      have hx := pos x (by simp)
      omega
    | succ n =>
      have tail : ∀ p y s, xs = p ++ y :: s → p.length + y.charge ≤ n := by
        intro p y s e
        have bound := each (x :: p) y s (by rw [List.cons_append, e])
        simp only [List.length_cons] at bound
        omega
      obtain ⟨height, cost⟩ := ih n (fun y hy => pos y (by simp [hy])) tail
      constructor
      · simpa using height
      · have eq : mass (x :: xs) = x.charge + mass xs := by simp [mass]
        change 2 * mass xs ≤ n * n.succ at cost
        rw [eq, Nat.succ_mul n (n.succ + 1), Nat.mul_succ n n.succ]
        omega

theorem budget (cap : Nat) (cache : List K) (xs : List (Frame K))
    (start : fresh false cache xs) (pos : ∀ x ∈ xs, 1 ≤ x.charge)
    (full : probes cap cache xs) :
    xs.length ≤ cap ∧ 2 * mass xs ≤ cap * (cap + 1) := by
  apply triangular cap xs pos
  intro p x s e
  apply full p x s e
  apply recenter (p ++ [x]) s cache cache (fun _ a => a)
  simpa [List.append_assoc, ← e] using start

/-- Charging each of the three visits even if it is a cache hit forces
    exponential width along a chain of mandatory nested slots. -/
theorem slotChain (w : Nat → Nat) (positive : ∀ i, 1 ≤ w i)
    (step : ∀ i, 1 + 3 * w i ≤ w (i+1)) (i : Nat) :
    3^i ≤ w i := by
  induction i with
  | zero => exact positive 0
  | succ i ih =>
    have h := step i
    rw [Nat.pow_succ]
    omega

#print axioms recenter
#print axioms budget
#print axioms slotChain
end DepthBudget
