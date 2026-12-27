import Mathlib.Order.Monotone.Basic
import Mathlib.Data.Nat.Basic

/-! Semantic check of lexicographic descent. Branches query the input of
a NOT, with all earlier NOT outputs fixed by the path. Only one path is
used for the final monotone circuit. -/
namespace PortCheck

variable {X A : Type} [Preorder X]

inductive Tree (X : Type) [Preorder X] : ℕ → Type
  | leaf (out : X → Bool) (inc : Monotone out) : Tree X 0
  | fork {n : ℕ} (test : X → Bool) (inc : Monotone test)
      (lo hi : Tree X n) : Tree X (n+1)

namespace Tree
variable {n : ℕ}

def rank : {q : ℕ} → Tree X q → X → ℕ
  | _, .leaf .., _ => 0
  | _, @fork _ _ q g _ l h, x => if g x then 2^q + h.rank x else l.rank x

def eval : {q : ℕ} → Tree X q → X → Bool
  | _, .leaf f _, x => f x
  | _, .fork g _ l h, x => if g x then h.eval x else l.eval x

-- Fix the trace at z. Retest only the ones, with the same earlier outputs.
def guard : {q : ℕ} → Tree X q → X → X → Bool
  | _, .leaf f _, _, x => f x
  | _, .fork g _ l h, z, x => if g z then g x && h.guard z x else l.guard z x

theorem bound (t : Tree X n) (x : X) : t.rank x < 2^n := by
  induction t with
  | leaf => simp [rank]
  | @fork n g _ l h il ih =>
    simp only [rank, Nat.pow_succ]
    split <;> omega

theorem down (t : Tree X n) {x z : X} (hx : x ≤ z) :
    t.rank x ≤ t.rank z ∧
    (t.guard z x = true ↔ t.rank x = t.rank z ∧ t.eval x = true) := by
  induction t with
  | leaf => simp [rank, eval, guard]
  | @fork q g inc l h il ih =>
    have hg := inc hx
    have low := l.bound x
    cases a : g x <;> cases b : g z
    · simpa [rank, guard, eval, a, b] using il
    · simp [rank, guard, eval, a, b]
      omega
    · rw [a,b] at hg
      exact absurd hg (by decide)
    · simpa [rank, guard, eval, a, b] using ih

-- Ready i z means i positive blocks are fixed and the rest are at the top.
-- put i z changes only the next block. U and V may leave a gap.
theorem extract (t : Tree X n) (m : ℕ) (enough : 2^n ≤ m)
    (U V : A → Prop) (Ready : ℕ → X → Prop) (put : ℕ → X → A → X)
    (z₀ : X) (start : Ready 0 z₀)
    (lower : ∀ i z, i < m → Ready i z → ∀ a, put i z a ≤ z)
    (pos : ∀ i z, i < m → Ready i z → ∀ a, U a →
      Ready (i+1) (put i z a) ∧ t.eval (put i z a) = true)
    (neg : ∀ i z, i < m → Ready i z → ∀ a, V a → t.eval (put i z a) = false) :
    ∃ i z, i < m ∧ Ready i z ∧
      (∀ a, U a → t.guard z (put i z a) = true) ∧
      (∀ a, V a → t.guard z (put i z a) = false) := by
  classical
  by_contra fail
  have step : ∀ i z, i < m → Ready i z →
      ∃ w, Ready (i+1) w ∧ t.rank w < t.rank z := by
    intro i z hi hz
    by_contra stall
    refine fail ⟨i,z,hi,hz,?_,?_⟩
    · intro a ha
      obtain ⟨next, out⟩ := pos i z hi hz a ha
      obtain ⟨le, eq⟩ := t.down (lower i z hi hz a)
      exact eq.mpr ⟨le.antisymm (le_of_not_gt (fun lt => stall ⟨_,next,lt⟩)),out⟩
    · intro a ha
      have eq := (t.down (lower i z hi hz a)).2
      simp [neg i z hi hz a ha] at eq
      exact eq
  have chain : ∀ i ≤ m, ∃ z, Ready i z ∧ t.rank z + i ≤ t.rank z₀ := by
    intro i
    induction i with
    | zero => exact fun _ => ⟨z₀,start,le_rfl⟩
    | succ i ih =>
      intro hi
      obtain ⟨z,hz,r⟩ := ih (by omega)
      obtain ⟨w,hw,s⟩ := step i z hi hz
      exact ⟨w,hw,by omega⟩
  obtain ⟨z,_,r⟩ := chain m le_rfl
  have cap := t.bound z₀
  omega

#print axioms bound
#print axioms down
#print axioms extract
end Tree
end PortCheck
