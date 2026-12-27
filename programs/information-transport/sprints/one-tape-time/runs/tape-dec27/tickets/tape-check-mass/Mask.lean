import Std

/- Counts for one fixed table of random transitions. Lists count their
   occurrences, including repeated seeds, query outputs and mask choices.
   The sampled word and each resampling map are fixed across tables.
   The witnessing mask and the exceptional records can depend on the table. -/
namespace TimedMask

variable {X R M Z Y : Type}

def total (xs : List X) (f : X → Nat) := (xs.map f).sum
def ind (b : Bool) : Nat := if b then 1 else 0
def count (xs : List X) (p : X → Bool) := total xs fun x => ind (p x)

theorem add (xs : List X) (f g : X → Nat) :
    total xs (fun x => f x + g x) = total xs f + total xs g := by
  induction xs with
  | nil => rfl
  | cons x xs ih => simp only [total, List.map_cons, List.sum_cons] at *; omega

theorem scale (xs : List X) (a : Nat) (f : X → Nat) :
    total xs (fun x => a * f x) = a * total xs f := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih => simp only [total, List.map_cons, List.sum_cons, Nat.mul_add] at *; omega

theorem bound (xs : List X) (f g : X → Nat)
    (h : ∀ x ∈ xs, f x ≤ g x) : total xs f ≤ total xs g := by
  induction xs with
  | nil => exact Nat.le_refl _
  | cons x xs ih =>
    exact Nat.add_le_add (h x (by simp)) (ih fun a ha => h a (by simp [ha]))

theorem term (xs : List X) (f : X → Nat) (x : X) (hx : x ∈ xs) :
    f x ≤ total xs f := by
  induction xs with
  | nil => simp at hx
  | cons y ys ih =>
    change f x ≤ f y + total ys f
    rcases List.mem_cons.mp hx with h|h
    · rw [h]; omega
    · have := ih h; omega

theorem exchange (xs : List X) (rs : List R) (f : X → R → Nat) :
    total xs (fun x => total rs (f x)) =
      total rs (fun r => total xs fun x => f x r) := by
  induction xs with
  | nil =>
    induction rs with
    | nil => rfl
    | cons r rs ih => simpa [total] using ih
  | cons x xs ih =>
    change total rs (f x) + total xs (fun y => total rs (f y)) =
      total rs (fun r => f x r + total xs fun y => f y r)
    rw [ih, add]

-- The exceptional event for a record lies over a short list of
-- projections. No conditional independence given the record is assumed.
theorem projected (xs : List X) (projection : X → Y) (bad : X → Bool)
    (small : List Y) [DecidableEq Y] (fiber : Nat)
    (cap : ∀ y ∈ small, count xs (fun x => decide (projection x = y)) ≤ fiber)
    (cover : ∀ x ∈ xs, bad x = true → projection x ∈ small) :
    count xs bad ≤ small.length * fiber := by
  let h (x : X) (y : Y) := ind (decide (projection x = y))
  calc
    _ ≤ total xs (fun x => total small (h x)) := by
      apply bound
      intro x hx
      cases he : bad x
      · exact Nat.zero_le _
      · simpa [h, ind] using term small (h x) (projection x) (cover x hx he)
    _ = _ := exchange xs small h
    _ ≤ total small (fun _ => fiber) := bound _ _ _ cap
    _ = _ := by
      clear cover cap
      induction small with
      | nil => simp [total]
      | cons y ys ih =>
        change fiber + total ys (fun _ => fiber) = _
        rw [ih, List.length_cons, Nat.succ_mul, Nat.add_comm]

def error (fast yes : Y → Bool) (y : Y) := fast y && !(yes y)

theorem leakage (zs : List Z) (fast yes : Y → Bool) (word : Z → Y) (D : Nat)
    (many : zs.length ≤ D * count zs (fun z => fast (word z)))
    (few : 2 * D * count zs (fun z => yes (word z)) ≤ zs.length) :
    zs.length ≤ 2 * D * count zs (fun z => error fast yes (word z)) := by
  have sub : count zs (fun z => fast (word z)) ≤
      count zs (fun z => yes (word z)) + count zs (fun z => error fast yes (word z)) := by
    unfold count
    rw [← add]
    apply bound
    intro z _
    cases h : fast (word z) <;> cases j : yes (word z) <;> simp [error, ind, h, j]
  have mul := Nat.mul_le_mul_left (2*D) sub
  rw [Nat.mul_add] at mul
  rw [Nat.mul_assoc 2 D] at mul
  omega

-- For each accepted draw the proof may pick a different record or mask.
-- The right side sums over a fixed family of queries, so it can later
-- be averaged with any law on the finite transition tables.
theorem transfer (xs : List X) (rs : List R) (ms : List M) (zs : List Z)
    (sample : X → Y) (mix : M → X → Z → Y) (fast yes : Y → Bool)
    (bad : R → X → Bool) (D : Nat)
    (witness : ∀ x ∈ xs, fast (sample x) = true →
      (∃ r ∈ rs, bad r x = true) ∨
      (∃ m ∈ ms, zs.length ≤ D * count zs (fun z => fast (mix m x z)) ∧
        2 * D * count zs (fun z => yes (mix m x z)) ≤ zs.length)) :
    zs.length * count xs (fun x => fast (sample x)) ≤
      zs.length * total rs (fun r => count xs (bad r)) +
      2 * D * total ms (fun m => total zs fun z =>
        count xs fun x => error fast yes (mix m x z)) := by
  let b (x : X) (r : R) := ind (bad r x)
  let e (x : X) (m : M) (z : Z) := ind (error fast yes (mix m x z))
  have h (x : X) (hx : x ∈ xs) :
      zs.length * ind (fast (sample x)) ≤
      zs.length * total rs (b x) +
        2 * D * total ms (fun m => total zs (e x m)) := by
    cases hit : fast (sample x)
    · simp [ind]
    · simp only [ind, ↓reduceIte, Nat.mul_one]
      rcases witness x hx hit with ⟨r, hr, hbad⟩|⟨m, hm, many, few⟩
      · have one : 1 ≤ total rs (b x) := by
          simpa [b, ind, hbad] using term rs (b x) r hr
        have := Nat.mul_le_mul_left zs.length one
        omega
      · have leak := leakage zs fast yes (mix m x) D many few
        have step := Nat.mul_le_mul_left (2*D)
          (term ms (fun j => total zs (e x j)) m hm)
        exact Nat.le_trans (Nat.le_trans leak step) (Nat.le_add_left _ _)
  have sum := bound xs _ _ h
  rw [add, scale, scale, scale, exchange xs rs b,
      exchange xs ms (fun x m => total zs (e x m))] at sum
  have flip (m : M) := exchange xs zs (fun x => e x m)
  simp only [flip] at sum
  exact sum

#print axioms projected
#print axioms transfer
end TimedMask
