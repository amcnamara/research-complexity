import Std

/-!
The charging step in the proof of (4), over a finite list with replacement.
All weights are scaled to naturals. A mark means a shared evaluation point.
A multiplicative weight counts exact observations in common. No independence
of bits at the same point is assumed.
-/
namespace Overlap

variable {α : Type}

abbrev Step (α : Type) := List α → α → Nat
abbrev Flag (α : Type) := List α → α → Bool

def weight (w : Step α) : List α → List α → Nat
  | _, [] => 1
  | pre, x :: xs => w pre x * weight w (x :: pre) xs

def marks (f : Flag α) : List α → List α → Nat
  | _, [] => 0
  | pre, x :: xs => (if f pre x then 1 else 0) + marks f (x :: pre) xs

def covered (f : Flag α) : List α → List α → Prop
  | _, [] => True
  | pre, x :: xs => (f pre x = true ∨ f xs x = true) ∧ covered f (x :: pre) xs

theorem marks_le (f : Flag α) (pre xs : List α) :
    marks f pre xs ≤ xs.length := by
  induction xs generalizing pre with
  | nil => simp [marks]
  | cons x xs ih =>
    have := ih (x :: pre)
    simp only [marks, List.length_cons]
    split <;> omega

theorem append_one (f : Flag α) (pre xs : List α) (x : α) :
    marks f pre (xs ++ [x]) =
      marks f pre xs + (if f (xs.reverse ++ pre) x then 1 else 0) := by
  induction xs generalizing pre with
  | nil => simp [marks]
  | cons a xs ih => simp [marks, ih, Nat.add_assoc]

theorem both (f : Flag α) (pre xs : List α) (h : covered f pre xs) :
    xs.length ≤ marks f pre xs + marks f [] xs.reverse := by
  induction xs generalizing pre with
  | nil => simp
  | cons a xs ih =>
    rw [covered] at h
    have := ih (a :: pre) h.2
    simp only [List.length_cons, List.reverse_cons, append_one,
      List.reverse_reverse, List.append_nil, marks]
    rcases h.1 with u | u <;> rw [if_pos u] <;> omega

def charged (w : Step α) (f : Flag α) (a b : Nat) : Step α :=
  fun pre x => w pre x * (if f pre x then a + b else a)

theorem factor (w : Step α) (f : Flag α) (a b : Nat) (pre xs : List α) :
    weight (charged w f a b) pre xs =
      weight w pre xs * (a ^ (xs.length - marks f pre xs) * (a + b) ^ marks f pre xs) := by
  induction xs generalizing pre with
  | nil => simp [weight, marks]
  | cons x xs ih =>
    have h := marks_le f (x :: pre) xs
    simp only [weight, charged, marks, List.length_cons] at *
    rw [ih]
    cases e : f pre x
    · simp only [Bool.false_eq_true, if_false, Nat.zero_add]
      rw [show xs.length + 1 - marks f (x :: pre) xs =
        xs.length - marks f (x :: pre) xs + 1 by omega, Nat.pow_succ]
      ac_rfl
    · simp only [if_true]
      rw [Nat.add_comm 1, Nat.add_sub_add_right, Nat.pow_succ]
      ac_rfl

theorem many (w : Step α) (f : Flag α) (a b t : Nat) (xs : List α)
    (len : xs.length = 2 * t) (high : t ≤ marks f [] xs) :
    (a*b)^t * weight w [] xs ≤ weight (charged w f a b) [] xs := by
  have hl := marks_le f [] xs
  let u := xs.length - marks f [] xs
  let v := marks f [] xs - t
  have eq : a ^ t * b ^ t = a ^ u * (a ^ v * b ^ t) := by
    rw [← Nat.mul_assoc, ← Nat.pow_add, show u + v = t by unfold u v; omega]
  rw [factor, Nat.mul_comm, Nat.mul_pow, eq]
  apply Nat.mul_le_mul_left
  apply Nat.mul_le_mul_left
  have h := Nat.mul_le_mul (Nat.pow_le_pow_left (Nat.le_add_right a b) v)
    (Nat.pow_le_pow_left (Nat.le_add_left b a) t)
  rwa [← Nat.pow_add, show v + t = marks f [] xs by unfold v; omega] at h

theorem two_orders (w : Step α) (f : Flag α) (a b t : Nat) (xs : List α)
    (len : xs.length = 2 * t) (symm : weight w [] xs = weight w [] xs.reverse)
    (h : covered f [] xs) :
    (a*b)^t * weight w [] xs ≤
      weight (charged w f a b) [] xs + weight (charged w f a b) [] xs.reverse := by
  have := both f [] xs h
  by_cases h1 : t ≤ marks f [] xs
  · exact Nat.le_add_right_of_le (many w f a b t xs len h1)
  · rw [symm, Nat.add_comm]
    exact Nat.le_add_right_of_le (many w f a b t xs.reverse (by simpa) (by omega))

def tally (pool : List α) (g : α → Nat) := (pool.map g).sum

theorem t_le (pool : List α) (g h : α → Nat) (le : ∀ x, g x ≤ h x) :
    tally pool g ≤ tally pool h := by
  induction pool with
  | nil => exact Nat.le_refl 0
  | cons x xs ih => exact Nat.add_le_add (le x) ih

theorem t_add (pool : List α) (g h : α → Nat) :
    tally pool (fun x => g x + h x) = tally pool g + tally pool h := by
  induction pool with
  | nil => rfl
  | cons x xs ih =>
    unfold tally at *
    simp only [List.map_cons, List.sum_cons, ih]
    ac_rfl

theorem t_mul (pool : List α) (a : Nat) (f : α → Nat) :
    tally pool (fun x => a * f x) = a * tally pool f := by
  induction pool with
  | nil => simp [tally]
  | cons x xs ih =>
    unfold tally at *
    simp only [List.map_cons, List.sum_cons, ih, Nat.mul_add]

theorem commute (p q : List α) (g : α → α → Nat) :
    tally p (fun x => tally q (g x)) = tally q (fun y => tally p (fun x => g x y)) := by
  induction p with
  | nil =>
    change 0 = tally q (fun _ => 0)
    clear g
    induction q with
    | nil => rfl
    | cons a q ih => exact (congrArg (fun n => 0 + n) ih)
  | cons a p ih =>
    change tally q (g a) + tally p _ = tally q (fun y => g a y + tally p (fun x => g x y))
    rw [t_add, ih]

def mass (pool : List α) : Nat → (List α → Nat) → Nat
  | 0, g => g []
  | n+1, g => tally pool fun x => mass pool n (fun xs => g (x :: xs))

theorem m_add (pool : List α) (n : Nat) (f g : List α → Nat) :
    mass pool n (fun xs => f xs + g xs) = mass pool n f + mass pool n g := by
  induction n generalizing f g with
  | zero => rfl
  | succ n ih => simp only [mass, ih, t_add]

theorem m_mul (pool : List α) (n a : Nat) (f : List α → Nat) :
    mass pool n (fun xs => a * f xs) = a * mass pool n f := by
  induction n generalizing f with
  | zero => rfl
  | succ n ih => simp only [mass, ih, t_mul]

theorem m_le (pool : List α) (n : Nat) (f g : List α → Nat)
    (le : ∀ xs, xs.length = n → f xs ≤ g xs) :
    mass pool n f ≤ mass pool n g := by
  induction n generalizing f g with
  | zero => exact le [] rfl
  | succ n ih =>
    apply t_le
    intro x
    apply ih
    exact fun xs len => le (x :: xs) (by simp [len])

theorem last (pool : List α) (n : Nat) (g : List α → Nat) :
    tally pool (fun y => mass pool n (fun xs => g (xs ++ [y]))) = mass pool (n+1) g := by
  induction n generalizing g with
  | zero => rfl
  | succ n ih =>
    simp only [mass, List.cons_append]
    rw [commute]
    congr 1
    funext x
    exact ih (fun xs => g (x :: xs))

theorem reverse_mass (pool : List α) (n : Nat) (g : List α → Nat) :
    mass pool n (fun xs => g xs.reverse) = mass pool n g := by
  induction n generalizing g with
  | zero => rfl
  | succ n ih =>
    rw [mass, ← last]
    congr 1
    funext x
    simp only [List.reverse_cons]
    exact ih (fun xs => g (xs ++ [x]))

theorem iterate (pool : List α) (w : Step α) (M n : Nat)
    (bound : ∀ pre, pre.length < n → tally pool (w pre) ≤ M) :
    ∀ (k : Nat) (pre : List α), pre.length + k ≤ n →
      mass pool k (weight w pre) ≤ M^k := by
  intro k
  induction k with
  | zero => intros; simp [mass, weight]
  | succ k ih =>
    intro pre len
    rw [mass]
    calc
      _ ≤ tally pool (fun x => M^k * w pre x) := by
        apply t_le
        intro x
        simp only [weight, m_mul]
        rw [Nat.mul_comm (M^k)]
        exact Nat.mul_le_mul_left _ (ih (x :: pre) (by simp only [List.length_cons]; omega))
      _ ≤ M^(k+1) := by
        rw [t_mul, Nat.pow_succ]
        exact Nat.mul_le_mul_left _ (bound pre (by omega))

def marked (w : Step α) (f : Flag α) : Step α :=
  fun pre x => if f pre x then w pre x else 0

theorem local_cost (pool : List α) (w : Step α) (f : Flag α) (a b : Nat)
    (pre : List α) (hw : tally pool (w pre) ≤ 2 * pool.length)
    (he : b * tally pool (marked w f pre) ≤ 2 * a * pool.length) :
    tally pool (charged w f a b pre) ≤ 4 * a * pool.length := by
  have id : charged w f a b pre = fun x => a * w pre x + b * marked w f pre x := by
    funext x
    simp only [charged, marked]
    split <;> simp [Nat.mul_add, Nat.mul_comm]
  rw [id, t_add, t_mul, t_mul]
  have h := Nat.add_le_add (Nat.mul_le_mul_left a hw) he
  rwa [← Nat.mul_assoc a, Nat.mul_comm a 2, ← Nat.add_mul, ← Nat.add_mul] at h

/-- The summand v vanishes off the tuples without isolated points and is
    bounded by the uncentered repetition weight on all remaining tuples. -/
theorem charge_moment (pool : List α) (w : Step α) (f : Flag α) (a b t : Nat)
    (v : List α → Nat)
    (dom : ∀ xs, xs.length = 2*t → v xs ≤ weight w [] xs)
    (cov : ∀ xs, xs.length = 2*t → v xs ≠ 0 → covered f [] xs)
    (same : ∀ xs, xs.length = 2*t → weight w [] xs = weight w [] xs.reverse)
    (ordinary : ∀ pre, pre.length < 2*t → tally pool (w pre) ≤ 2 * pool.length)
    (special : ∀ pre, pre.length < 2*t →
      b * tally pool (marked w f pre) ≤ 2 * a * pool.length) :
    (a*b)^t * mass pool (2*t) v ≤ 2 * (4 * a * pool.length)^(2*t) := by
  let c := charged w f a b
  have M := iterate pool c (4 * a * pool.length) (2*t)
    (fun pre l => local_cost pool w f a b pre (ordinary pre l) (special pre l))
    (2*t) [] (by simp)
  rw [← m_mul, Nat.two_mul ((4 * a * pool.length)^(2*t))]
  calc
    _ ≤ mass pool (2*t) (fun xs => weight c [] xs + weight c [] xs.reverse) := by
      apply m_le
      intro xs len
      by_cases hv : v xs = 0
      · simp [hv]
      · exact Nat.le_trans (Nat.mul_le_mul_left _ (dom xs len))
          (two_orders w f a b t xs len (same xs len) (cov xs len hv))
    _ ≤ _ := by
      rw [m_add, reverse_mass]
      exact Nat.add_le_add M M

#print axioms both
#print axioms two_orders
#print axioms reverse_mass
#print axioms charge_moment
end Overlap
