import Shortest
import ReadOnce

/-!
The short-prefix graph only bounds how many rows are needed.
Every row describes the original graph. The test budget is imposed
only on actual, consistent diagonal inputs, not on arbitrary paths.
-/

namespace Adaptive.Plan
open Finset

variable {n k : ℕ} {S : Type} (P : Plan n S)

/-- Read the same bit of a each time its coordinate is requested. -/
def spent (a : Address n) : ℕ → S → ℕ
  | 0, _ => 0
  | t+1, s =>
    match P.ask (t+1) s with
    | none => spent a t (P.edge (t+1) s false)
    | some j => 1 + spent a t (P.edge (t+1) s (a j))

variable [DecidableEq S]

theorem replay_short (out : S → Bool) (name : Node S → Dest k) (rows : Fin k → Entry n k)
    (pad : Fin n) (T : ℕ) (start : S) (D : ℕ)
    (ok : P.records out name rows pad (P.shortTests T start D))
    {t c : ℕ} {s : S} (pre : P.Prefix T start t s c)
    (a : Address n) (budget : c + P.spent a t s ≤ D) :
    follow rows a (D-c) (P.skip out name t s) = P.run out a t s := by
  induction t generalizing c s with
  | zero => cases D-c <;> simp [skip,follow,run]
  | succ t ih =>
    cases test : P.ask (t+1) s with
    | none =>
      simp [spent,test] at budget
      have step := pre.step false
      simp [charge,test] at step
      simpa [skip,run,test] using ih step budget
    | some j =>
      simp [spent,test] at budget
      obtain ⟨id,hn,hr⟩ := ok _ (P.short_mem T start D pre (by omega) (by simp [test]))
      have step := pre.step (a j)
      simp [charge,test] at step
      have sub := ih step (by omega)
      rw [show D-c = D-(c+1)+1 by omega]
      simpa [skip,run,test,hn,follow,hr,entry] using sub

theorem compress_short [Fintype S] (hn : 0 < n) (out : S → Bool) (T : ℕ) (start : S)
    (D : ℕ) (budget : ∀ a, P.spent a T start ≤ D) :
    ∃ m : Report n (slots D (Fintype.card S)), ∀ a, decode D m a = P.run out a T start := by
  obtain ⟨name,rows,ok⟩ := P.rows_exist out _ (P.short_count T start D) ⟨0,hn⟩
  refine ⟨(P.skip out name T start, rows), ?_⟩
  intro a
  exact P.replay_short out name rows ⟨0,hn⟩ T start D ok .init a
    (by simpa using budget a)

#print axioms compress_short
end Adaptive.Plan

namespace FullRead.Machine

variable {n : ℕ} {S : Type} (M : Machine n S)

/-- Use the parent machine with a new time horizon. Wire identities in
the two address copies remain distinct when evaluating the input. -/
def length (n : ℕ) := n^2 + 2^n

def reads (z : Input n) : ℕ → ℕ
  | 0 => 0
  | t+1 => reads z t + if (M.wire t (M.run z t)).isLeft then 1 else 0

def budget : Prop := ∀ (a : Addr n) (V : Table n), M.reads (diag a V) (length n) ≤ n^2

def freezeTable (V : Table n) : Adaptive.Plan n S where
  ask u s := Sum.elim (fun p => some p.2) (fun _ => none) (M.wire (length n-u) s)
  go u s b := M.move (length n-u) s (Sum.elim (fun _ => b) V (M.wire (length n-u) s))

/-- The fixed-table plan preserves output and counts every address
read, including repeated reads that hit the same wire. -/
theorem simulate (V : Table n) (a : Addr n) (u t : ℕ) (time : t+u = length n) :
    (M.freezeTable V).run M.answer a u (M.run (diag a V) t) =
      M.answer (M.run (diag a V) (length n)) ∧
    M.reads (diag a V) t + (M.freezeTable V).spent a u (M.run (diag a V) t) =
      M.reads (diag a V) (length n) := by
  induction u generalizing t with
  | zero =>
    simp at time
    simp [Adaptive.Plan.run,Adaptive.Plan.spent,time]
  | succ u ih =>
    have h := ih (t+1) (by omega)
    have clock : length n - (u+1) = t := by omega
    rw [Adaptive.Plan.run,Adaptive.Plan.spent]
    rw [run,reads] at h
    cases e : M.wire t (M.run (diag a V) t) <;>
      simp only [freezeTable,Adaptive.Plan.edge,clock,e,Sum.elim_inl,Sum.elim_inr,
        Sum.isLeft,Option.isSome_some,Option.isSome_none,Bool.false_eq_true,if_true,if_false,
        Nat.add_assoc,Nat.zero_add] at h ⊢ <;> exact h

theorem record [Fintype S] (hn : 0 < n) (bound : M.budget) (V : Table n) :
    ∃ m : Adaptive.Report n (Adaptive.slots (n^2) (Fintype.card S)),
    ∀ a, Adaptive.decode (n^2) m a = M.answer (M.run (diag a V) (length n)) := by
  classical
  have h (a : Addr n) := M.simulate V a (length n) 0 (by simp)
  have cost (a : Addr n) : (M.freezeTable V).spent a (length n) M.initial ≤ n^2 := by
    have eq := (h a).2
    rw [reads,Nat.zero_add,run] at eq
    exact eq.trans_le (bound a V)
  obtain ⟨m,ok⟩ := (M.freezeTable V).compress_short hn M.answer _ _ _ cost
  exact ⟨m,fun a => (ok a).trans (h a).1⟩

#print axioms record
end FullRead.Machine
