import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

/-!
Finite continuation trees for one pair. Freeze a word and algorithmic
tapes. The first branch is a reply that reduces the absolute vote gap
(or goes from zero to one). On other positions either reply can play
this role. Its probability is either one quarter or three quarters.
The two children can have unrelated continuations.
-/
namespace Pilot

inductive Site
  | a | b | other

inductive Tree
  | halt
  | ask (site : Site) (likely : Bool) (first second : Tree)

def depth : Tree → ℕ
  | .halt => 0
  | .ask _ _ t u => max (depth t) (depth u) + 1

def inward (n : ℕ) : ℕ := if n = 0 then 1 else n - 1

def move (s : Site) (f : ℕ → ℕ) (a b : ℕ) : ℕ × ℕ :=
  match s with
  | .a => (f a, b)
  | .b => (a, f b)
  | .other => (a, b)

theorem safe {a b d : ℕ} (s : Site) (hd : 2 ≤ d) (ha : a < d) (hb : b < d) :
    (move s inward a b).1 < d ∧ (move s inward a b).2 < d := by
  cases s <;> simp only [move, inward] <;> (try split_ifs) <;> omega

/-- Probability that neither vote gap reaches d in this subtree,
    starting with the current state also tested. -/
noncomputable def avoid (d : ℕ) : Tree → ℕ → ℕ → ℝ
  | .halt, a, b => if a < d ∧ b < d then 1 else 0
  | .ask s likely t u, a, b =>
    if a < d ∧ b < d then
      let lo := move s inward a b
      let hi := move s Nat.succ a b
      let x := avoid d t lo.1 lo.2
      let y := avoid d u hi.1 hi.2
      if likely then (3*x+y)/4 else (x+3*y)/4
    else 0

theorem nonneg (d : ℕ) (t : Tree) (a b : ℕ) : 0 ≤ avoid d t a b := by
  induction t generalizing a b with
  | halt => simp only [avoid]; split <;> norm_num
  | ask s likely t u ih jh =>
    have x := ih (move s inward a b).1 (move s inward a b).2
    have y := jh (move s Nat.succ a b).1 (move s Nat.succ a b).2
    cases likely <;> simp only [avoid, Bool.false_eq_true, if_false, if_true] <;>
      split <;> linarith only [x, y]

theorem avoidQuarter {d : ℕ} (hd : 2 ≤ d) (t : Tree) (T a b : ℕ)
    (ht : depth t ≤ T) (ha : a < d) (hb : b < d) :
    (1/4 : ℝ)^T ≤ avoid d t a b := by
  induction t generalizing T a b with
  | halt =>
    rw [avoid, if_pos ⟨ha, hb⟩]
    exact pow_le_one₀ (by norm_num) (by norm_num)
  | ask s likely t u ih _ =>
    simp only [depth] at ht
    cases T with
    | zero => omega
    | succ T =>
      have h := safe s hd ha hb
      have x := ih T _ _ (by omega) h.1 h.2
      have y := nonneg d u (move s Nat.succ a b).1 (move s Nat.succ a b).2
      have p : 0 ≤ (1/4 : ℝ)^T := by positivity
      rw [pow_succ]
      cases likely <;> simp only [avoid, if_pos (And.intro ha hb), Bool.false_eq_true,
        if_false, if_true] <;> linarith only [x, y, p]

/-- A label b determined at the prefix would require zero probability
    for the default a on the remaining finite continuation. -/
theorem excludeB {d k T a b : ℕ} (t : Tree)
    (hd : 2 ≤ d) (hk : k < d) (ht : depth t ≤ T)
    (readBound : a + b ≤ k) (mustHit : avoid d t a b = 0) : False := by
  have h := avoidQuarter hd t T a b ht (by omega) (by omega)
  have p : 0 < (1/4 : ℝ)^T := by positivity
  linarith only [h, p, mustHit]

/-- Leading read price for an a label on all groups, with slack. -/
theorem price (q ρ e : ℝ)
    (wrong : 2/9 ≤ q + e) (charge : 2/3 * (7/3 + q) ≤ ρ + e) :
    46/27 ≤ ρ + (5/3)*e := by
  linarith only [wrong, charge]

/- Test (11) with all denominators removed. The coordinates of a
   difference are (u xor w, v, w). Translation in these coordinates
   is bitwise xor. -/
abbrev Bits := Bool × Bool × Bool

def diff (x y : Bits) : Bits :=
  (xor x.1 y.1, xor x.2.1 y.2.1, xor x.2.2 y.2.2)

def mass (x : Bits) : ℤ :=
  if x.1 || x.2.1 then (if x.2.2 then 4 else 2)
  else (if x.2.2 then 1 else 8)

def tau (x : Bits) : ℤ := (if x.1 then 1 else 0) - (if x.2.1 then 1 else 0)
def nineR (x : Bits) : ℤ := (if x.2.2 then 80 else 64) * tau x

def total (f : Bits → ℤ) : ℤ :=
  f (false,false,false) + f (false,false,true) + f (false,true,false) +
  f (false,true,true) + f (true,false,false) + f (true,false,true) +
  f (true,true,false) + f (true,true,true)

theorem inverseChannel (z : Bits) :
    total (fun x => mass (diff x z) * nineR x) = 72 * mass z * tau z := by
  rcases z with ⟨a,b,c⟩
  cases a <;> cases b <;> cases c <;> decide

theorem centered : total nineR = 0 := by decide

#print axioms safe
#print axioms nonneg
#print axioms avoidQuarter
#print axioms excludeB
#print axioms price
#print axioms inverseChannel
#print axioms centered

end Pilot
