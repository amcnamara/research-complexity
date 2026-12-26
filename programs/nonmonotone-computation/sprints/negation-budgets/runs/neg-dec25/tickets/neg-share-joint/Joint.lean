import Std

/-!
The two downsets at rank zero, with the same word in both events.
This file uses integer counts on the fair coin cube. The last lemma
uses common-denominator aggregates of these counts.
-/
namespace Joint

abbrev Tape := List Bool
abbrev Event := Tape → Bool

def tally : Nat → Event → Nat
  | 0, f => (f []).toNat
  | n+1, f => tally n (fun z => f (false :: z)) + tally n (fun z => f (true :: z))

def down : Nat → Event → Prop
  | 0, _ => True
  | n+1, f => down n (fun z => f (false :: z)) ∧ down n (fun z => f (true :: z)) ∧
      ∀ z, z.length = n → f (true :: z) = true → f (false :: z) = true

theorem monotoneCount (n : Nat) (f g : Event)
    (h : ∀ z, z.length = n → f z = true → g z = true) : tally n f ≤ tally n g := by
  induction n generalizing f g with
  | zero =>
    have sub := h [] rfl
    cases a : f [] <;> cases b : g [] <;> simp [a, b, tally] at sub ⊢
  | succ n ih =>
    rw [tally, tally]
    exact Nat.add_le_add (ih _ _ (fun z e => h (false :: z) (by simp [e])))
      (ih _ _ (fun z e => h (true :: z) (by simp [e])))

private theorem combine {a b c d L R N : Nat} (ab : b ≤ a) (cd : d ≤ c)
    (l : a*c ≤ N*L) (r : b*d ≤ N*R) :
    (a+b)*(c+d) ≤ (N+N)*(L+R) := by
  obtain ⟨i, ai⟩ := Nat.exists_eq_add_of_le ab
  obtain ⟨j, cj⟩ := Nat.exists_eq_add_of_le cd
  rw [ai, cj] at l ⊢
  simp only [Nat.add_mul, Nat.mul_add] at l ⊢
  omega

/-- Fair product measure version of Harris's inequality. -/
theorem harris (n : Nat) (f g : Event) (hf : down n f) (hg : down n g) :
    tally n f * tally n g ≤ 2^n * tally n (fun z => f z && g z) := by
  induction n generalizing f g with
  | zero =>
    cases a : f [] <;> cases b : g [] <;> simp [tally, a, b]
  | succ n ih =>
    rw [down] at hf hg
    rw [tally, tally, tally, Nat.pow_succ, Nat.mul_two]
    exact combine (monotoneCount n _ _ hf.2.2) (monotoneCount n _ _ hg.2.2)
      (ih _ _ hf.1 hg.1) (ih _ _ hf.2.1 hg.2.1)

structure Trial where
  pos : Event  -- rank is positive
  a : Event    -- first bit
  c : Event    -- second bit

namespace Trial
def left (f : Trial) : Event := fun z => !(f.pos z || f.a z)
def right (f : Trial) : Event := fun z => !(f.pos z || f.c z)
def w (f : Trial) : Event := fun z => !(f.pos z) && f.a z
def ok (f : Trial) : Event := fun z => !(f.a z) && f.c z
def miss (f : Trial) : Event := fun z => f.left z && f.right z

def fix (f : Trial) (k : Bool) : Trial where
  pos z := f.pos (k :: z)
  a z := f.a (k :: z)
  c z := f.c (k :: z)

theorem counts (n : Nat) (f : Trial) :
    let X := tally n f.left
    let Y := tally n f.right
    let W := tally n f.w
    let C := tally n f.c
    let P := tally n f.ok
    let I := tally n f.miss
    P ≤ C ∧ I + W + P ≤ 2^n ∧ W + P ≤ Y + C ∧ X + W ≤ 2^n ∧
    X + W + tally n f.pos = 2^n := by
  induction n generalizing f with
  | zero =>
    cases hp : f.pos [] <;> cases ha : f.a [] <;> cases hc : f.c [] <;>
      simp [tally, miss, left, right, w, ok, hp, ha, hc] <;> decide
  | succ n ih =>
    have l := ih (f.fix false)
    have r := ih (f.fix true)
    unfold miss left right w ok at l r ⊢
    simp only [tally, fix, Nat.pow_succ] at l r ⊢
    omega

end Trial


private theorem linearize {N X Y W C P I a : Nat} (hn : 0 < N)
    (counts : P ≤ C ∧ I + W + P ≤ N ∧ W + P ≤ Y + C ∧ X + W ≤ N)
    (corr : X*Y ≤ N*I) (good : 2*N ≤ 3*P+a) :
    X + 6*W + 2*N ≤ 6*C + 4*a := by
  let D := N+a-3*W
  let V := 3*C+a-2*N
  have d : D + 3*W = N+a := by unfold D; omega
  have v : V + 2*N = 3*C+a := by unfold V; omega
  have cap : 3*I ≤ D := by omega
  have need : N ≤ D+V+3*Y := by omega
  have xx : X ≤ N := by omega
  have small : X*N ≤ N*(2*(D+V)) := by
    calc
      X*N ≤ X*(D+V+3*Y) := Nat.mul_le_mul_left X need
      _ = X*(D+V)+3*(X*Y) := by
          rw [Nat.mul_add X (D+V), ← Nat.mul_assoc X 3, Nat.mul_comm X 3, Nat.mul_assoc]
      _ ≤ N*(D+V)+3*(N*I) :=
          Nat.add_le_add (Nat.mul_le_mul_right (D+V) xx) (Nat.mul_le_mul_left 3 corr)
      _ = N*(D+V+3*I) := by
          rw [Nat.mul_add N (D+V), ← Nat.mul_assoc N 3, Nat.mul_comm N 3, Nat.mul_assoc]
      _ ≤ N*(2*(D+V)) := Nat.mul_le_mul_left N (by omega)
  rw [Nat.mul_comm X N] at small
  have := Nat.le_of_mul_le_mul_left small hn
  omega

/-- A linear inequality valid separately at every input whose target is 01.
The success hypothesis concerns the whole pair. -/
theorem mixed (n a : Nat) (f : Trial)
    (hl : down n f.left) (hr : down n f.right)
    (good : 2*2^n ≤ 3*tally n f.ok+a) :
    tally n f.left + 6*tally n f.w + 2*2^n ≤ 6*tally n f.c + 4*a := by
  obtain ⟨h₁,h₂,h₃,h₄,_⟩ := f.counts n
  exact linearize (Nat.pow_pos (by decide : 0 < 2))
    ⟨h₁,h₂,h₃,h₄⟩ (harris n f.left f.right hl hr) good

/-- From column 2 to the end, sum all drops. -/
theorem tail (N loss : Nat) (U : Nat → Nat) (t : Nat)
    (step : ∀ j, 2 ≤ j → j < t → 3*U j + N ≤ 3*U (j+1) + loss)
    (k : Nat) (within : 2+k ≤ t) :
    3*U 2 + k*N ≤ 3*U (2+k) + k*loss := by
  induction k with
  | zero => simp
  | succ k ih =>
    have prev := ih (by omega)
    have next := step (2+k) (by omega) (by omega)
    rw [Nat.succ_mul k N, Nat.succ_mul k loss, ← Nat.add_assoc 2 k 1]
    omega

/-- All quantities have the same scale. N is unit mass, a is three times
the success shortfall, d is three times the bound on one positive drop.
The cut estimates and averaging of the local lemma are hypotheses. -/
theorem obstruction (N a d b t X W C : Nat) (U : Nat → Nat)
    (width : t = 3*b) (positive : 1 ≤ b) (cap : U t ≤ b*N)
    (rank : N ≤ X+W+U 1)
    (first : 3*X ≤ N+a+d)
    (joint : X+6*W+2*N ≤ 6*C+4*a)
    (second : 3*(U 1+C) ≤ 3*U 2+N+a+(b+1)*d)
    (step : ∀ j, 2 ≤ j → j < t →
      3*U j + N ≤ 3*U (j+1) + (2*a+(b+1)*d)) :
    N ≤ 6*t*(2*a+(b+1)*d) := by
  let loss := 2*a+(b+1)*d
  obtain ⟨k, tk⟩ := Nat.exists_eq_add_of_le (by omega : 2 ≤ t)
  have bound := tail N loss U t step k (by omega)
  rw [← tk] at bound
  have total : 3*U t ≤ (2+k)*N := by
    rw [← tk, width, Nat.mul_assoc]
    rw [width] at cap
    exact Nat.mul_le_mul_left 3 cap
  rw [Nat.add_mul] at total
  change N ≤ 6*t*loss
  rw [tk, Nat.mul_assoc, Nat.add_mul]
  have h : d ≤ (b+1)*d := by rw [Nat.add_mul]; simp
  unfold loss at *
  omega

#print axioms harris
#print axioms Trial.counts
#print axioms mixed
#print axioms obstruction
end Joint
