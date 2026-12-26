import Std

/- Adaptive transcript coupling in (20). Use one entry per full sample, with
   the common denominator suppressed. A transcript may stop inspecting lines
   early. Unobserved independent bits can be sampled as unpinned bits. -/
namespace AdaptiveDuties

/-- On a fresh fair bit the two multipliers are 1,1 when unpinned and
    2,0 or 0,2 when pinned. Later answers can depend on earlier bits.
    A permutation allows a different spare position for each opposite path. -/
inductive Split : List Nat → Prop
  | tip : Split [1]
  | branch {p q : List Nat} {u v : Nat} :
    Split p → Split q → p.length = q.length → u + v = 2 →
    Split (p.map (u * ·) ++ q.map (v * ·))
  | perm {p q : List Nat} : Split p → p.Perm q → Split q

private theorem app (p q : List Nat) : (p ++ q).sum = p.sum + q.sum := by
  induction p with
  | nil => simp
  | cons _ _ ih => simp [ih, Nat.add_assoc]

private theorem scale (p : List Nat) (u : Nat) :
    (p.map (u * ·)).sum = u * p.sum := by
  induction p with
  | nil => simp
  | cons _ _ ih => simp [ih, Nat.mul_add]

private theorem reorder {p q : List Nat} (h : p.Perm q) : p.sum = q.sum := by
  induction h with
  | nil => rfl
  | cons _ _ ih => simp [ih]
  | swap => simp only [List.sum_cons]; omega
  | trans _ _ h₁ h₂ => exact h₁.trans h₂

theorem normalized {p : List Nat} (h : Split p) : p.sum = p.length := by
  induction h with
  | tip => rfl
  | branch _ _ same tw a b =>
    rw [app, scale, scale, a, b, List.length_append, List.length_map,
        List.length_map, same, ← Nat.add_mul, tw, Nat.two_mul]
  | perm _ h ih => exact (reorder h).symm.trans (ih.trans h.length_eq)

variable {A B : Type}

def mass (l : List A) (f : A → Nat) : Nat := (l.map f).sum

private theorem consMass (x : A) (xs : List A) (f : A → Nat) :
    mass (x::xs) f = f x + mass xs f := rfl

private theorem plus (xs : List A) (f g : A → Nat) :
    mass xs (fun x => f x + g x) = mass xs f + mass xs g := by
  induction xs with
  | nil => rfl
  | cons _ _ ih => rw [consMass, ih, consMass, consMass]; omega

private theorem exchange (xs : List A) (ys : List B) (f : A → B → Nat) :
    mass xs (fun x => mass ys (f x)) = mass ys (fun y => mass xs (fun x => f x y)) := by
  induction xs with
  | nil =>
    change 0 = mass ys (fun _ => 0)
    induction ys with
    | nil => rfl
    | cons _ _ ih => rw [consMass, Nat.zero_add]; exact ih
  | cons x xs ih =>
    rw [consMass, ih, ← plus]
    rfl

private theorem bound (xs : List A) (f g : A → Nat)
    (le : ∀ x ∈ xs, f x ≤ g x) : mass xs f ≤ mass xs g := by
  induction xs with
  | nil => exact Nat.le_refl _
  | cons x xs ih =>
    rw [consMass, consMass]
    exact Nat.add_le_add (le x (List.mem_cons_self ..))
      (ih (fun y hy => le y (List.mem_cons_of_mem _ hy)))

def hits (xs : List A) (f : A → Bool) : Nat :=
  mass xs (fun x => if f x then 1 else 0)

private theorem weighted (xs : List A) (ys : List B) (w : A → B → Nat)
    (ok : ∀ x ∈ xs, Split (ys.map (w x))) (flag : A → Nat) :
    mass xs (fun x => mass ys (fun y => w x y * flag x)) = ys.length * mass xs flag := by
  induction xs with
  | nil => simp [mass]
  | cons x xs ih =>
    have one : mass ys (fun y => w x y * flag x) = ys.length * flag x := by
      have hz := normalized (ok x (List.mem_cons_self ..))
      rw [List.length_map] at hz
      unfold mass
      rw [show (fun y => w x y * flag x) = (fun y => flag x * w x y) from
        funext (fun _ => Nat.mul_comm _ _), ← Function.comp_def, ← List.map_map,
        scale, hz, Nat.mul_comm]
    rw [consMass, one, ih (fun z hz => ok z (List.mem_cons_of_mem _ hz)),
      consMass, Nat.mul_add]

/-- Sum greater than one for the two child events forces joint success with
    positive mass. There need not be a common weight table for all children. -/
theorem simultaneous (xs : List A) (ys : List B) (w : A → B → Nat)
    (rows : ∀ x ∈ xs, Split (ys.map (w x)))
    (cols : ∀ y ∈ ys, Split (xs.map (fun x => w x y)))
    (f : A → Bool) (g : B → Bool)
    (excess : ys.length * hits xs f + xs.length * hits ys g > ys.length * xs.length) :
    ∃ x ∈ xs, ∃ y ∈ ys, w x y > 0 ∧ f x = true ∧ g y = true := by
  apply Classical.byContradiction
  intro bad
  let l := fun x => if f x then 1 else 0
  let r := fun y => if g y then 1 else 0
  have hb : mass xs (fun x => mass ys (fun y => w x y * l x + w x y * r y)) ≤
      mass xs (fun x => mass ys (w x)) := by
    apply bound
    intro x hx
    apply bound
    intro y hy
    by_cases pos : w x y > 0
    · have h : ¬(f x = true ∧ g y = true) :=
        fun both => bad ⟨x, hx, y, hy, pos, both⟩
      cases a : f x <;> cases b : g y <;> simp_all only [l, r, Bool.false_eq_true,
        ↓reduceIte, Nat.mul_zero, Nat.mul_one, Nat.add_zero, Nat.zero_add,
        Nat.le_refl, Nat.zero_le, and_self, not_true_eq_false]
    · have zero : w x y = 0 := by omega
      simp [zero]
  have total : mass xs (fun x => mass ys (w x)) = ys.length * xs.length := by
    have all := weighted xs ys w rows (fun _ => 1)
    have ones : mass xs (fun _ => 1) = xs.length := by
      clear all hb bad excess cols rows
      induction xs with
      | nil => rfl
      | cons _ _ ih => rw [consMass, List.length_cons, Nat.add_comm, ih]
    simpa only [Nat.mul_one, ones] using all
  have decomp : (fun x => mass ys (fun y => w x y * l x + w x y * r y)) =
      (fun x => mass ys (fun y => w x y * l x) + mass ys (fun y => w x y * r y)) :=
    funext (fun x => plus ys (fun y => w x y * l x) (fun y => w x y * r y))
  rw [total, decomp, plus, weighted xs ys w rows l,
    exchange xs ys (fun x y => w x y * r y),
    weighted ys xs (fun y x => w x y) cols r] at hb
  exact Nat.not_lt_of_le hb excess

#print axioms normalized
#print axioms simultaneous
end AdaptiveDuties
