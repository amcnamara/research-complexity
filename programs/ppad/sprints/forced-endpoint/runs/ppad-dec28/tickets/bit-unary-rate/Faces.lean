import Mathlib.Data.Rat.Cast.Order
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Costs of exact signed integer lists versus normalized sums of absolute
   mixed differences. No short-certificate hypothesis in this comparison. -/
namespace FaceCost

def Word : ℕ → Type
  | 0 => Unit
  | n+1 => Bool × Word n

abbrev Fn (n : ℕ) := Word n → ℤ
variable {n : ℕ}

def low (f : Fn (n+1)) : Fn n := fun x => f (false, x)
def high (f : Fn (n+1)) : Fn n := fun x => f (true, x)
def delta (f : Fn (n+1)) : Fn n := high f - low f

def join (a b : Fn n) : Fn (n+1) :=
  fun x => if x.1 then b x.2 else a x.2

/-- One signed cube. The sign is stored at width zero. -/
inductive Atom : {n : ℕ} → Fn n → Prop
  | unit (s : ℤ) (h : |s| = 1) : Atom (n := 0) (fun _ => s)
  | both {n} {a : Fn n} : Atom a → Atom (join a a)
  | left {n} {a : Fn n} : Atom a → Atom (join a 0)
  | right {n} {a : Fn n} : Atom a → Atom (join 0 a)

/-- Flat addition with multiplicity. -/
inductive Cost (n : ℕ) : Fn n → ℚ → Prop
  | zero : Cost n 0 0
  | atom {a : Fn n} : Atom a → Cost n a 1
  | add {a b : Fn n} {k l} : Cost n a k → Cost n b l → Cost n (a+b) (k+l)

def W : (n : ℕ) → Fn n → ℚ
  | 0, f => |(f () : ℚ)|
  | n+1, f => (W n (low f) + W n (high f) + W n (delta f)) / 2

lemma nonneg (n : ℕ) (a : Fn n) : 0 ≤ W n a := by
  induction n with
  | zero => simp [W]
  | succ n ih =>
    rw [W]
    exact div_nonneg (add_nonneg (add_nonneg (ih _) (ih _)) (ih _)) (by decide)

lemma spread {a : Fn n} {k} (h : Cost n a k) :
    Cost (n+1) (join a a) k ∧ Cost (n+1) (join a 0) k ∧ Cost (n+1) (join 0 a) k := by
  induction h with
  | zero =>
    have eq : join (0 : Fn n) 0 = 0 := by funext x; simp [join]
    rw [eq]
    exact ⟨.zero, .zero, .zero⟩
  | atom h => exact ⟨.atom (.both h), .atom (.left h), .atom (.right h)⟩
  | @add a b k l _ _ h g =>
    have h1 : join (a+b) (a+b) = join a a + join b b := by
      funext x; simp [join]
    have h2 : join (a+b) 0 = join a 0 + join b 0 := by
      funext x; cases x with | mk i w => cases i <;> simp [join]
    have h3 : join 0 (a+b) = join 0 a + join 0 b := by
      funext x; cases x with | mk i w => cases i <;> simp [join]
    rw [h1, h2, h3]
    exact ⟨.add h.1 g.1, .add h.2.1 g.2.1, .add h.2.2 g.2.2⟩

lemma negate_atom {a : Fn n} (h : Atom a) : Atom (-a) := by
  induction h with
  | unit z hz => exact .unit (-z) (by rw [abs_neg, hz])
  | @both n a _ ih =>
    have e : -(join a a) = join (-a) (-a) := by funext x; simp [join]
    rw [e]; exact .both ih
  | @left n a _ ih =>
    have e : -(join a 0) = join (-a) 0 := by
      funext x; cases x with | mk i w => cases i <;> simp [join]
    rw [e]; exact .left ih
  | @right n a _ ih =>
    have e : -(join 0 a) = join 0 (-a) := by
      funext x; cases x with | mk i w => cases i <;> simp [join]
    rw [e]; exact .right ih

lemma negate {a : Fn n} {k} (h : Cost n a k) : Cost n (-a) k := by
  induction h with
  | zero => rw [neg_zero]; exact .zero
  | atom h => exact .atom (negate_atom h)
  | add _ _ ih jh => rw [neg_add]; exact .add ih jh

lemma numeric (a b c : ℚ) (ha : 0 ≤ a) (hb : 0 ≤ b) (h : a ≤ c) (g : b ≤ c) :
    a^2+b^2 ≤ ((a+b+c)/2)^2 := by
  rcases le_total a b with e|e
  · nlinarith [mul_nonneg ha (sub_nonneg.mpr e),
      mul_nonneg (sub_nonneg.mpr g) (show 0 ≤ 2*a+3*b+c by linarith)]
  · nlinarith [mul_nonneg hb (sub_nonneg.mpr e),
      mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ 3*a+2*b+c by linarith)]

lemma base (z : ℤ) : Cost 0 (fun _ => z) |(z : ℚ)| := by
  have nat (r : ℕ) : Cost 0 (fun _ => (r : ℤ)) (r : ℚ) := by
    induction r with
    | zero => simpa using (Cost.zero (n := 0))
    | succ r ih =>
      push_cast
      exact .add ih (.atom (.unit 1 (by decide)))
  cases z with
  | ofNat k => simpa using nat k
  | negSucc k =>
    have e : |(Int.negSucc k : ℚ)| = ((k+1 : ℕ) : ℚ) := by
      rw [Int.negSucc_eq, Int.cast_neg, abs_neg, Int.cast_add, Int.cast_natCast, Int.cast_one, Nat.cast_add, Nat.cast_one, abs_of_nonneg]
      exact add_nonneg (Nat.cast_nonneg _) (by decide)
    rw [e]
    simpa [Int.negSucc_eq, Pi.neg_def] using negate (nat (k+1))

theorem square (n : ℕ) (f : Fn n) : ∃ k, Cost n f k ∧ k ≤ (W n f)^2 := by
  induction n with
  | zero =>
    have e : f = fun _ => f () := by funext x; cases x; rfl
    refine ⟨_, e.symm ▸ base (f ()), ?_⟩
    rw [W, ← Int.cast_abs]
    exact_mod_cast (show |f ()| ≤ |f ()|^2 by
      have h := abs_nonneg (f ())
      rcases eq_or_lt_of_le h with r | r
      · rw [← r]; simp
      · nlinarith [show 1 ≤ |f ()| by omega])
  | succ n ih =>
    obtain ⟨x, hx, ex⟩ := ih (low f)
    obtain ⟨y, hy, ey⟩ := ih (high f)
    obtain ⟨z, hz, ez⟩ := ih (delta f)
    have ha := nonneg n (low f)
    have hb := nonneg n (high f)
    have hc := nonneg n (delta f)
    rw [W]
    by_cases e : W n (low f) ≤ W n (delta f)
    · by_cases g : W n (high f) ≤ W n (delta f)
      · have r : f = join (low f) 0 + join 0 (high f) := by
          funext u; cases u with | mk i w => cases i <;> simp [join, low, high]
        exact ⟨x+y, r.symm ▸ Cost.add (spread hx).2.1 (spread hy).2.2,
          (add_le_add ex ey).trans (numeric _ _ _ ha hb e g)⟩
      · have r : f = join (low f) (low f) + join 0 (delta f) := by
          funext u; cases u with | mk i w => cases i <;> simp [join, low, delta, high, add_comm]
        refine ⟨x+z, r.symm ▸ Cost.add (spread hx).1 (spread hz).2.2, ?_⟩
        have t := numeric _ _ _ ha hc (e.trans (le_of_not_ge g)) (le_of_not_ge g)
        rw [add_right_comm] at t
        exact (add_le_add ex ez).trans t
    · by_cases g : W n (high f) ≤ W n (low f)
      · have r : f = join (high f) (high f) + join (-delta f) 0 := by
          funext u; cases u with | mk i w => cases i <;> simp [join, low, delta, high, add_comm]
        refine ⟨y+z, r.symm ▸ Cost.add (spread hy).1 (spread (negate hz)).2.1, ?_⟩
        have t := numeric _ _ _ hb hc g (le_of_not_ge e)
        rw [add_comm (_+_) (W n (low f)), ← add_assoc] at t
        exact (add_le_add ey ez).trans t
      · have r : f = join (low f) (low f) + join 0 (delta f) := by
          funext u; cases u with | mk i w => cases i <;> simp [join, low, delta, high, add_comm]
        refine ⟨x+z, r.symm ▸ Cost.add (spread hx).1 (spread hz).2.2, ?_⟩
        have t := numeric _ _ _ ha hc (le_of_not_ge g)
          ((le_of_not_ge e).trans (le_of_not_ge g))
        rw [add_right_comm] at t
        exact (add_le_add ex ez).trans t

#print axioms square
end FaceCost
