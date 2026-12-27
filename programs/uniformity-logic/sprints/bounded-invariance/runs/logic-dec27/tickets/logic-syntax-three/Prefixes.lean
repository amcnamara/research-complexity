import Std

/- Finite dyadic version of the two-prefix maximal inequality.
   Everything is a count. Each one-coordinate conditional average
   is scaled by the number of strings, so no division is needed. -/
namespace PrefixMax

def Bits : Nat → Type
  | 0 => Unit
  | n+1 => Bool × Bits n

def atBit {n : Nat} (f : Bits (n+1) → Nat) (b : Bool) : Bits n → Nat :=
  fun x => f (b,x)

def total : (n : Nat) → (Bits n → Nat) → Nat
  | 0, f => f ()
  | n+1, f => total n (atBit f false) + total n (atBit f true)

theorem plus (n : Nat) (f g : Bits n → Nat) :
    total n (fun x => f x + g x) = total n f + total n g := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [total]
    unfold atBit
    rw [ih, ih]
    omega

theorem times (n a : Nat) (f : Bits n → Nat) :
    total n (fun x => a * f x) = a * total n f := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [total]
    unfold atBit
    rw [ih, ih, Nat.mul_add]

theorem constant (n a : Nat) : total n (fun _ => a) = 2^n * a := by
  induction n with
  | zero => simp [total]
  | succ n ih =>
    simp only [total]
    unfold atBit
    simp only [ih, Nat.pow_succ', Nat.two_mul, Nat.add_mul]

theorem mono (n : Nat) {f g : Bits n → Nat} (h : ∀ x, f x ≤ g x) :
    total n f ≤ total n g := by
  induction n with
  | zero => exact h ()
  | succ n ih =>
    rw [total, total]
    exact Nat.add_le_add (ih (fun x => h (false,x))) (ih (fun x => h (true,x)))

theorem swap (n m : Nat) (f : Bits n → Bits m → Nat) :
    total n (fun x => total m (f x)) =
    total m (fun y => total n (fun x => f x y)) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [total, plus]
    unfold atBit
    rw [ih (fun x => f (false,x)), ih (fun x => f (true,x))]

def avg : (n : Nat) → Nat → (Bits n → Nat) → Bits n → Nat
  | 0, _, f, _ => total 0 f
  | n+1, 0, f, _ => total (n+1) f
  | n+1, i+1, f, (b,x) => 2 * avg n i (atBit f b) x

def best : (n : Nat) → (Bits n → Nat) → Bits n → Nat
  | 0, f, _ => total 0 f
  | n+1, f, (b,x) => max (total (n+1) f) (2 * best n (atBit f b) x)

theorem avg_mono (n i : Nat) {f g : Bits n → Nat} (h : ∀ x, f x ≤ g x)
    (x : Bits n) : avg n i f x ≤ avg n i g x := by
  induction n generalizing i with
  | zero => exact mono 0 h
  | succ n ih =>
    change Bool × Bits n at x
    obtain ⟨b,x⟩ := x
    cases i with
    | zero => exact mono (n+1) h
    | succ i =>
      exact Nat.mul_le_mul_left 2 (ih i (f := atBit f b) (g := atBit g b) (fun z => h (b,z)) x)

theorem avg_best (n i : Nat) (f : Bits n → Nat) (x : Bits n) :
    avg n i f x ≤ best n f x := by
  induction n generalizing i with
  | zero => exact Nat.le_refl _
  | succ n ih =>
    change Bool × Bits n at x
    obtain ⟨b,x⟩ := x
    rw [best]
    cases i with
    | zero => exact Nat.le_max_left _ _
    | succ i =>
      exact Nat.le_trans (Nat.mul_le_mul_left 2 (ih i (atBit f b) x)) (Nat.le_max_right _ _)

def flag (t z : Nat) := if t ≤ z then 1 else 0

theorem weak (n t : Nat) (f : Bits n → Nat) :
    t * total n (fun x => flag t (best n f x)) ≤ 2^n * total n f := by
  induction n generalizing t with
  | zero =>
    simp only [total, best, Nat.pow_zero, Nat.one_mul, flag]
    split <;> simp_all
  | succ n ih =>
    by_cases h : t ≤ total (n+1) f
    · have bound : total (n+1) (fun x => flag t (best (n+1) f x)) ≤ 2^(n+1) := by
        have one (x : Bits (n+1)) : flag t (best (n+1) f x) ≤ 1 := by
          unfold flag
          split <;> omega
        simpa only [constant, Nat.mul_one] using mono _ one
      exact Nat.le_trans (Nat.mul_le_mul h bound) (Nat.le_of_eq (Nat.mul_comm ..))
    let u := (t+1)/2
    have cutoff (b : Bool) (x : Bits n) :
        flag t (best (n+1) f (b,x)) = flag u (best n (atBit f b) x) := by
      simp only [flag, best, u]
      split <;> split <;> omega
    have half (b : Bool) :
        t * total n (fun x => flag t (best (n+1) f (b,x))) ≤
          2^(n+1) * total n (atBit f b) := by
      simp only [cutoff]
      have tu : t ≤ 2*u := by unfold u; omega
      rw [Nat.pow_succ', Nat.mul_assoc]
      apply Nat.le_trans (Nat.mul_le_mul_right _ tu)
      rw [Nat.mul_assoc]
      exact Nat.mul_le_mul_left _ (ih _ _)
    rw [total, Nat.mul_add, total, Nat.mul_add]
    exact Nat.add_le_add (half false) (half true)

theorem layered (n m r : Nat) (f : Bits n → Nat) :
    total n (fun x => min (2^m*r) (best n f x)) ≤
      2^n*r + 2*m*(2^n*total n f) := by
  induction m with
  | zero =>
    simp only [Nat.pow_zero, Nat.one_mul, Nat.mul_zero, Nat.zero_mul, Nat.add_zero]
    have cap (x : Bits n) : min r (best n f x) ≤ r := Nat.min_le_left ..
    simpa only [constant] using mono _ cap
  | succ m ih =>
    let t := 2^m*r
    have step (x : Bits n) :
        min (2^(m+1)*r) (best n f x) ≤
          min t (best n f x) + 2*(t * flag t (best n f x)) := by
      rw [Nat.pow_succ', Nat.mul_assoc]
      change min (2*t) _ ≤ _
      unfold flag
      split <;> simp only [Nat.mul_one, Nat.mul_zero] <;> omega
    have summed := mono n step
    rw [plus, times, times] at summed
    apply Nat.le_trans summed
    have h := weak n t f
    rw [Nat.mul_succ, Nat.add_mul]
    unfold t at *
    omega

def mass (n : Nat) (f : Bits n → Bits n → Nat) :=
  total n (fun x => total n (f x))

def major (n : Nat) (f : Bits n → Bits n → Nat) (x y : Bits n) :=
  best n (fun z => best n (f z) y) x

def box (n i j : Nat) (f : Bits n → Bits n → Nat) (x y : Bits n) :=
  avg n i (fun z => avg n j (f z) y) x

theorem dominates (n i j : Nat) (f : Bits n → Bits n → Nat) (x y : Bits n) :
    box n i j f x y ≤ major n f x y :=
  Nat.le_trans (avg_mono n i (fun z => avg_best n j (f z) y) x) (avg_best n i _ x)

theorem best_le (n L : Nat) {f : Bits n → Nat} (hf : ∀ x, f x ≤ L) (x : Bits n) :
    best n f x ≤ 2^n * L := by
  induction n with
  | zero =>
    rw [Nat.pow_zero, Nat.one_mul]
    exact hf ()
  | succ n ih =>
    change Bool × Bits n at x
    obtain ⟨b,x⟩ := x
    rw [best]
    have h := mono _ hf
    rw [constant] at h
    have h2 : 2 * best n (atBit f b) x ≤ 2^(n+1)*L := by
      rw [Nat.pow_succ', Nat.mul_assoc]
      exact Nat.mul_le_mul_left _ (ih (f := atBit f b) (fun z => hf (b,z)) x)
    omega

-- E is represented by its indicator f. G can be any set of pairs
-- admitting a certifying rectangle, chosen after seeing both strings.
theorem two_prefixes (n m t : Nat) (f G : Bits n → Bits n → Nat)
    (hf : ∀ x y, f x y ≤ 1) (hg : ∀ x y, G x y ≤ 1)
    (enough : 2^n * 2^n ≤ 2^m * mass n f)
    (cert : ∀ x y, G x y = 1 → ∃ i j, t ≤
      box n i j (fun a b => 2^n * f a b) x y) :
    t * mass n G ≤ (1+2*m) * (2^n * 2^n * 2^n) * mass n f := by
  let F : Bits n → Bits n → Nat := fun x y => 2^n * f x y
  have point (x y : Bits n) : G x y ≤ flag t (major n F x y) := by
    by_cases h : G x y = 1
    · obtain ⟨i,j,hi⟩ := cert x y h
      have ok : t ≤ major n F x y := Nat.le_trans hi (dominates n i j F x y)
      simp [flag, ok, h]
    · have := hg x y
      omega
  have first (y : Bits n) :
      t * total n (fun x => G x y) ≤ 2^n * total n (fun x => best n (F x) y) :=
    Nat.le_trans (Nat.mul_le_mul_left _ (mono n (fun x => point x y)))
      (weak _ _ (fun x => best n (F x) y))
  have second (x : Bits n) :
      total n (fun y => best n (F x) y) ≤
        2^n*mass n f + 2*m*(2^n*(2^n*total n (f x))) := by
    have small (y : Bits n) : F x y ≤ 2^n := by
      simpa [F] using Nat.mul_le_mul_left (2^n) (hf x y)
    have cap (y : Bits n) : min (2^m * mass n f) (best n (F x) y) =
        best n (F x) y := Nat.min_eq_right (Nat.le_trans (best_le _ _ small y) enough)
    have bound := layered n m (mass n f) (F x)
    simp only [cap] at bound
    unfold F at bound
    rw [times] at bound
    exact bound
  have outer := mono _ first
  rw [times, times, ← swap n n G, ← swap n n (fun x y => best n (F x) y)] at outer
  apply Nat.le_trans outer
  apply Nat.le_trans (Nat.mul_le_mul_left _ (mono _ second))
  rw [plus, constant, times, times, times]
  unfold mass
  rw [Nat.mul_add, Nat.add_mul, Nat.add_mul, Nat.one_mul]
  exact Nat.le_of_eq (by congr 1 <;> ac_rfl)

#print axioms weak
#print axioms two_prefixes

end PrefixMax
