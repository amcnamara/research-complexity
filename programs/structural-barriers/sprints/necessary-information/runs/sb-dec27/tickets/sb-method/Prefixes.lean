import Std

/-!
The finite averaging in (3) of barrier.md. A test consists of its
largest row and the lower rows in one nonempty binary dependence.
All randomness is one list of seeds. The rows need not be independent.
-/
namespace Orientation

abbrev Word := Nat → Bool

def total {α : Type} (xs : List α) (f : α → Nat) := (xs.map f).sum

theorem plus {α : Type} (xs : List α) (f g : α → Nat) :
    total xs (fun a => f a + g a) = total xs f + total xs g := by
  induction xs with
  | nil => simp [total]
  | cons a xs ih =>
    change f a + g a + total xs _ = (f a + total xs f) + (g a + total xs g)
    rw [ih]
    omega

theorem ones {α : Type} (xs : List α) : total xs (fun _ => 1) = xs.length := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    change 1 + total xs _ = xs.length + 1
    rw [ih, Nat.add_comm]

theorem zeros {α : Type} (xs : List α) : total xs (fun _ => 0) = 0 := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    change 0 + total xs _ = _
    rw [ih]

def hit (p : Bool) : Nat := if p then 1 else 0

def extend (x : Word) (n : Nat) (b : Bool) : Word :=
  fun i => if i = n then b else x i

def seeds : Nat → List Word
  | 0 => [fun _ => false]
  | n+1 => (seeds n).flatMap fun x => [extend x n false, extend x n true]

theorem split (n : Nat) (f g : Word → Nat)
    (step : ∀ x, f (extend x n false) + f (extend x n true) = g x) :
    total (seeds (n+1)) f = total (seeds n) g := by
  rw [seeds]
  generalize seeds n = xs
  induction xs with
  | nil => simp [total]
  | cons x xs ih =>
    change f (extend x n false) + (f (extend x n true) + total (xs.flatMap fun y => [extend y n false, extend y n true]) f) = g x + total xs g
    rw [← Nat.add_assoc, step, ih]

theorem length (n : Nat) : (seeds n).length = 2^n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [seeds, Nat.pow_succ, ← ih]
    generalize seeds n = xs
    clear ih
    induction xs with
    | nil => rfl
    | cons x xs ih =>
      simp only [List.flatMap_cons, List.length_append, List.length_cons,
        List.length_nil, ih]
      omega

structure Test where
  v : Nat
  low : List Nat
  smaller : ∀ j ∈ low, j < v

def lower (x : Word) (h : Nat) (js : List Nat) : Bool :=
  js.foldr (fun j r => xor (x (j+h)) r) false

def zeroPrefix (a : Test) (x : Word) : Nat → Bool
  | 0 => true
  | h+1 => zeroPrefix a x h && (x (a.v+h) == lower x h a.low)

theorem lower_unchanged (a : Test) (x : Word) (n h : Nat) (b : Bool)
    (hn : a.v+h ≤ n) :
    lower (extend x n b) h a.low = lower x h a.low := by
  have small := a.smaller
  generalize a.low = js at *
  induction js with
  | nil => rfl
  | cons j js ih =>
    have lim := small j (by simp)
    have ne : j+h ≠ n := by omega
    have rest := ih (fun i hi => small i (by simp [hi]))
    simp only [lower, List.foldr_cons] at rest ⊢
    rw [rest]
    simp [extend, ne]

theorem prefix_unchanged (a : Test) (x : Word) (n t : Nat) (b : Bool)
    (hn : a.v+t ≤ n) :
    zeroPrefix a (extend x n b) t = zeroPrefix a x t := by
  induction t with
  | zero => rfl
  | succ h ih =>
    have ne : a.v+h ≠ n := by omega
    rw [zeroPrefix, zeroPrefix, ih (by omega), lower_unchanged a x n h b (by omega)]
    simp [extend, ne]

/-- Each test succeeds on exactly a 2^(-t) fraction of the seeds. -/
theorem exact_count (a : Test) (n t : Nat) (hn : a.v+t ≤ n) :
    total (seeds n) (fun x => hit (zeroPrefix a x t)) * 2^t = 2^n := by
  induction n generalizing t with
  | zero =>
    have : t = 0 := by omega
    subst t
    rfl
  | succ n ih =>
    by_cases top : a.v+t = n+1
    · cases t with
      | zero =>
        simp only [zeroPrefix, hit, if_true, Nat.pow_zero, Nat.mul_one, ones, length]
      | succ h =>
        have hv : a.v+h = n := by omega
        have step : ∀ x, hit (zeroPrefix a (extend x n false) (h+1)) +
            hit (zeroPrefix a (extend x n true) (h+1)) = hit (zeroPrefix a x h) := by
          intro x
          rw [zeroPrefix, zeroPrefix, prefix_unchanged a x n h false (Nat.le_of_eq hv),
            prefix_unchanged a x n h true (Nat.le_of_eq hv), lower_unchanged a x n h false (Nat.le_of_eq hv),
            lower_unchanged a x n h true (Nat.le_of_eq hv), hv]
          cases zeroPrefix a x h <;> cases lower x h a.low <;> simp [hit, extend]
        rw [split n _ (fun x => hit (zeroPrefix a x h)) step, Nat.pow_succ,
          ← Nat.mul_assoc, ih h (Nat.le_of_eq hv), Nat.pow_succ]
    · have hv : a.v+t ≤ n := by omega
      let f := fun x => hit (zeroPrefix a x t)
      have step : ∀ x, f (extend x n false) + f (extend x n true) = f x + f x := by
        intro x
        simp only [f, prefix_unchanged a x n t _ hv]
      rw [split n f (fun x => f x + f x) step, plus, Nat.add_mul, Nat.pow_succ]
      dsimp [f]
      rw [ih t hv]
      omega

def fails (tests : List Test) (t : Nat) (x : Word) : Bool :=
  tests.any fun a => zeroPrefix a x t

theorem total_le {α : Type} (xs : List α) (f g : α → Nat)
    (h : ∀ x ∈ xs, f x ≤ g x) : total xs f ≤ total xs g := by
  induction xs with
  | nil => exact Nat.le_refl _
  | cons a xs ih =>
    exact Nat.add_le_add (h a (by simp)) (ih (fun x hx => h x (by simp [hx])))

theorem union_bound (tests : List Test) (n t : Nat)
    (ht : ∀ a ∈ tests, a.v+t ≤ n) :
    total (seeds n) (fun x => hit (fails tests t x)) * 2^t ≤ tests.length * 2^n := by
  induction tests with
  | nil => simp [fails, hit, zeros]
  | cons a xs ih =>
    let f := fun x => hit (zeroPrefix a x t)
    let g := fun x => hit (fails xs t x)
    have h : ∀ x ∈ seeds n, hit (fails (a::xs) t x) ≤ f x + g x := by
      intro x _
      change hit (zeroPrefix a x t || fails xs t x) ≤ f x + g x
      dsimp [f, g]
      cases zeroPrefix a x t <;> cases fails xs t x <;> decide
    have hb := Nat.mul_le_mul_right (2^t) (total_le (seeds n) _ _ h)
    rw [plus, Nat.add_mul] at hb
    have ea : total (seeds n) f * 2^t = 2^n := exact_count a n t (ht a (by simp))
    have eb : total (seeds n) g * 2^t ≤ xs.length * 2^n :=
      ih (fun j hj => ht j (by simp [hj]))
    rw [List.length_cons, Nat.succ_mul]
    omega

/-- Count failed widths k+u through k+u+d-1, even when the cap fails. -/
def waste (tests : List Test) (x : Word) (t : Nat) : Nat → Nat
  | 0 => 0
  | d+1 => hit (fails tests t x) + waste tests x (t+1) d

theorem shifted_tail (tests : List Test) (n k u : Nat) (size : tests.length ≤ 2^k)
    (cap : ∀ a ∈ tests, a.v+(k+u) ≤ n) :
    total (seeds n) (fun x => hit (fails tests (k+u) x)) * 2^u ≤ 2^n := by
  have h := Nat.le_trans (union_bound tests n (k+u) cap)
    (Nat.mul_le_mul_right (2^n) size)
  rw [Nat.pow_add, Nat.mul_comm (2^k) (2^u), ← Nat.mul_assoc,
    Nat.mul_comm (2^k) (2^n)] at h
  exact Nat.le_of_mul_le_mul_right h (Nat.pow_pos (by decide))

theorem mean_waste (tests : List Test) (n k u d : Nat) (size : tests.length ≤ 2^k)
    (cap : ∀ a ∈ tests, a.v+(k+u)+d ≤ n) :
    total (seeds n) (fun x => waste tests x (k+u) d) * 2^u ≤ 2 * 2^n := by
  induction d generalizing u with
  | zero =>
    simp [waste, zeros]
  | succ d ih =>
    have h1 := shifted_tail tests n k u size (fun a ha => by have := cap a ha; omega)
    have h2 := ih (u+1) (fun a ha => by have := cap a ha; omega)
    rw [← Nat.add_assoc, Nat.pow_succ, ← Nat.mul_assoc] at h2
    simp only [waste]
    rw [plus, Nat.add_mul]
    omega

structure Row (b : Nat) where
  k : Nat
  small : k ≤ b
  tests : List Test
  size : tests.length ≤ 2^k
  valid : ∀ a ∈ tests, a.v < b

def excess {b : Nat} (rows : List (Row b)) (x : Word) : Nat :=
  total rows fun r => waste r.tests x r.k (2*b-r.k)

theorem mean_excess {b : Nat} (rows : List (Row b)) :
    total (seeds (3*b-1)) (excess rows) ≤ rows.length * (2 * 2^(3*b-1)) := by
  induction rows with
  | nil => exact Nat.le_of_eq (by rw [List.length_nil, Nat.zero_mul]; exact zeros _)
  | cons r rows ih =>
    have bound := mean_waste r.tests (3*b-1) r.k 0 (2*b-r.k) r.size
      (fun a ha => by have := r.valid a ha; have := r.small; omega)
    rw [Nat.pow_zero, Nat.mul_one, Nat.add_zero] at bound
    let f := fun x => waste r.tests x r.k (2*b-r.k)
    change total _ (fun x => f x + excess rows x) ≤ _
    rw [plus, List.length_cons, Nat.succ_mul rows.length, Nat.add_comm]
    exact Nat.add_le_add ih bound

theorem scale {α : Type} (xs : List α) (f : α → Nat) (d : Nat) :
    total xs (fun x => f x * d) = total xs f * d := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih =>
    change f x * d + total xs _ = (f x + total xs f) * d
    rw [ih, Nat.add_mul]

theorem dichotomy (p : Word → Bool) (xs : List Word) :
    total xs (fun x => hit (p x)) + total xs (fun x => hit (!p x)) = xs.length := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    change (hit (p x) + total xs _) + (hit (!p x) + total xs _) = xs.length + 1
    have step : hit (p x) + hit (!p x) = 1 := by cases p x <;> rfl
    omega

/-- A common seed avoiding the full-width bad event and paying for all
    shorter prefixes. For the application, full.tests enumerates the
    nonempty subsets of all b rows, and r.tests the nonempty subsets
    of the r.k prescribed coordinates of the corresponding query row. -/
theorem choose_seed {b : Nat} (hb : 0 < b) (full : Row b) (rows : List (Row b)) :
    ∃ x ∈ seeds (3*b-1), fails full.tests (2*b) x = false ∧
      excess rows x ≤ 4 * rows.length := by
  let n := 3*b-1
  let p := fails full.tests (2*b)
  let good := fun x => hit (!p x)
  have bound := shifted_tail full.tests n b b
    (Nat.le_trans full.size (Nat.pow_le_pow_right (by decide) full.small))
    (fun a ha => by have := full.valid a ha; dsimp [n]; omega)
  rw [← Nat.two_mul] at bound
  have bad := Nat.le_trans (Nat.mul_le_mul_left _ (Nat.le_trans
    (Nat.le_refl (2^1)) (Nat.pow_le_pow_right (by decide) hb))) bound
  have dich := dichotomy p (seeds n)
  rw [length] at dich
  have half : 2^n ≤ total (seeds n) good * 2 := by
    change total (seeds n) (fun x => hit (p x)) * 2 ≤ 2^n at bad
    dsimp only [good]
    omega
  apply Classical.byContradiction
  intro no
  have small : total (seeds n) (fun x => good x * (4*rows.length+1)) ≤
      total (seeds n) (excess rows) := by
    apply total_le
    intro x hx
    by_cases fail : p x = true
    · simp [good, hit, fail]
    have ok : p x = false := Bool.eq_false_iff.mpr fail
    have over : ¬excess rows x ≤ 4*rows.length := fun he => no ⟨x,hx,ok,he⟩
    simp [good, hit, ok]
    omega
  rw [scale, Nat.mul_succ, Nat.mul_comm 4 rows.length, Nat.mul_left_comm (total (seeds n) good) rows.length 4] at small
  have cap : total (seeds n) (excess rows) ≤ rows.length * (2 * 2^n) := mean_excess rows
  have cmp := Nat.mul_le_mul_left rows.length (Nat.mul_le_mul_left 2 half)
  have eq : 2 * (total (seeds n) good * 2) = total (seeds n) good * 4 := by omega
  rw [eq] at cmp
  have pos : 0 < 2^n := Nat.pow_pos (by decide)
  omega

theorem within_budget (tests : List Test) (x : Word) (k d : Nat)
    (ok : fails tests (k+d) x = false) :
    ∃ t, k ≤ t ∧ t ≤ k+d ∧ fails tests t x = false ∧ t-k ≤ waste tests x k d := by
  induction d generalizing k with
  | zero => exact ⟨k, by omega, by omega, ok, by omega⟩
  | succ d ih =>
    cases hk : fails tests k x with
    | false => exact ⟨k, by omega, by omega, hk, by omega⟩
    | true =>
      have ok' : fails tests (k+1+d) x = false := by
        rw [show k+1+d = k+(d+1) by omega, ok]
      obtain ⟨t, hl, hu, pass, cost⟩ := ih (k+1) ok'
      refine ⟨t, by omega, by omega, pass, ?_⟩
      rw [waste, hk]
      change t-k ≤ 1 + _
      omega

/-- Every row gets a passing prefix. The budget is shared, and sublists of
    the full test family may repeat and may intersect arbitrarily. -/
theorem simultaneous {b : Nat} (hb : 0 < b) (full : Row b) (rows : List (Row b))
    (covered : ∀ r ∈ rows, ∀ a ∈ r.tests, a ∈ full.tests) :
    ∃ x ∈ seeds (3*b-1), ∃ width : Row b → Nat,
      (∀ r ∈ rows, r.k ≤ width r ∧ width r ≤ 2*b ∧ fails r.tests (width r) x = false) ∧
      total rows width ≤ total rows Row.k + 4 * rows.length := by
  obtain ⟨x, hx, ok, bound⟩ := choose_seed hb full rows
  let budget := fun r : Row b => waste r.tests x r.k (2*b-r.k)
  have each : ∀ r : Row b, ∃ t, t ≤ r.k + budget r ∧
      (r ∈ rows → r.k ≤ t ∧ t ≤ 2*b ∧ fails r.tests t x = false) := by
    intro r
    classical
    by_cases hr : r ∈ rows
    · have valid : fails r.tests (r.k + (2*b-r.k)) x = false := by
        rw [Nat.add_sub_of_le (show r.k ≤ 2*b by have := r.small; omega)]
        apply Bool.eq_false_iff.mpr
        intro bad
        obtain ⟨a, ha, he⟩ := List.any_eq_true.mp bad
        have yes : fails full.tests (2*b) x = true :=
          List.any_eq_true.mpr ⟨a, covered r hr a ha, he⟩
        rw [ok] at yes
        contradiction
      obtain ⟨t, hl, hu, pass, cost⟩ := within_budget r.tests x r.k (2*b-r.k) valid
      have := r.small
      refine ⟨t, ?_, fun _ => ⟨hl, by omega, pass⟩⟩
      dsimp only [budget]
      omega
    · exact ⟨0, Nat.zero_le _, fun h => False.elim (hr h)⟩
  let width := fun r => Classical.choose (each r)
  refine ⟨x,hx,width, fun r hr => (Classical.choose_spec (each r)).2 hr, ?_⟩
  have cost := total_le rows width (fun r => r.k + budget r)
    (fun r _ => (Classical.choose_spec (each r)).1)
  rw [plus rows Row.k budget] at cost
  exact Nat.le_trans cost (Nat.add_le_add_left bound _)

end Orientation

#print axioms Orientation.exact_count
#print axioms Orientation.mean_waste
#print axioms Orientation.choose_seed

#print axioms Orientation.simultaneous
