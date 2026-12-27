import Reach
import Mathlib.Data.Fintype.Sum
import Mathlib.Data.Fintype.BigOperators

/-!
A report describes every reachable test after suppressing the unary
stretches. The cost counts both successors of every test, not only the
edges used for the estimate in Reach.lean. A decoder sees no layer,
table, or seed beyond what is present in this one report.
-/

namespace Adaptive
open Finset

abbrev Address (n : ℕ) := Fin n → Bool
abbrev Table (n : ℕ) := Address n → Bool
abbrev Dest (k : ℕ) := Fin k ⊕ Bool
abbrev Entry (n k : ℕ) := Fin n × (Bool → Dest k)
abbrev Report (n k : ℕ) := Dest k × (Fin k → Entry n k)

theorem alphabet (n k : ℕ) :
    Fintype.card (Report n k) = (k+2) * (n * (k+2)^2)^k := by
  simp [Report,Entry,Dest,Fintype.card_fun]

variable {n k : ℕ} {S : Type}

def follow (rows : Fin k → Entry n k) (a : Address n) : ℕ → Dest k → Bool
  | _, .inr b => b
  | 0, .inl _ => false
  | d+1, .inl j => follow rows a d ((rows j).2 (a (rows j).1))

def decode (d : ℕ) (m : Report n k) (a : Address n) : Bool :=
  follow m.2 a d m.1

namespace Plan
variable (P : Plan n S) (out : S → Bool)

def run (a : Address n) : ℕ → S → Bool
  | 0, s => out s
  | t+1, s =>
    match P.ask (t+1) s with
    | none => run a t (P.edge (t+1) s false)
    | some j => run a t (P.edge (t+1) s (a j))

/-- Follow deterministic transitions to the next test or the output. -/
def skip (name : Node S → Dest k) : ℕ → S → Dest k
  | 0, s => .inr (out s)
  | t+1, s =>
    if (P.ask (t+1) s).isSome then name (t+1,s)
    else skip name t (P.edge (t+1) s false)

def entry (name : Node S → Dest k) (pad : Fin n) (x : Node S) : Entry n k :=
  ((P.ask x.1 x.2).getD pad, fun b => P.skip out name (x.1-1) (P.edge x.1 x.2 b))

variable [DecidableEq S]

/-- A possibly padded row table is correct on a given family of tests. -/
def records (name : Node S → Dest k) (rows : Fin k → Entry n k) (pad : Fin n)
    (A : Finset (Node S)) : Prop :=
  ∀ x ∈ A, ∃ j, name x = .inl j ∧ rows j = P.entry out name pad x

theorem rows_exist (A : Finset (Node S)) (small : A.card ≤ k) (pad : Fin n) :
    ∃ (name : Node S → Dest k) (rows : Fin k → Entry n k), P.records out name rows pad A := by
  classical
  obtain ⟨f⟩ : Nonempty (↥A ↪ Fin k) :=
    Function.Embedding.nonempty_of_card_le (by simpa using small)
  let name (x : Node S) : Dest k :=
    if hx : x ∈ A then .inl (f ⟨x,hx⟩) else .inr false
  let fill (x : ↥A) := P.entry out name pad x.val
  let blank (_ : Fin k) : Entry n k := (pad,fun _ => .inr false)
  refine ⟨name, Function.extend f fill blank, ?_⟩
  intro x hx
  exact ⟨f ⟨x,hx⟩,dif_pos hx,f.injective.extend_apply fill blank ⟨x,hx⟩⟩

theorem child_sub (t : ℕ) (s : S) (b : Bool) :
    P.tests t (P.edge (t+1) s b) ⊆ P.tests (t+1) s := by
  apply filter_subset_filter
  rw [reach]
  cases b
  · exact subset_union_left.trans (subset_insert _ _)
  · exact subset_union_right.trans (subset_insert _ _)

theorem replay (name : Node S → Dest k) (rows : Fin k → Entry n k) (pad : Fin n)
    (t : ℕ) (s : S) (d : ℕ) (ok : P.records out name rows pad (P.tests t s))
    (dep : P.depth t s ≤ d) (a : Address n) :
    follow rows a d (P.skip out name t s) = P.run out a t s := by
  induction t generalizing s d with
  | zero => cases d <;> simp [skip,follow,run]
  | succ t ih =>
    have rec (b : Bool) :
        P.records out name rows pad (P.tests t (P.edge (t+1) s b)) :=
      fun x h => ok x (P.child_sub t s b h)
    rw [depth] at dep
    cases test : P.ask (t+1) s with
    | none =>
      simp only [test,Option.isSome_none,Bool.false_eq_true,if_false] at dep
      have down : P.depth t (P.edge (t+1) s false) ≤ d := by omega
      simpa [skip,run,test] using ih _ d (rec false) down
    | some j =>
      obtain ⟨id,hn,hr⟩ := ok (t+1,s)
        (mem_filter.mpr ⟨P.root _ _, by simp [marked,test]⟩)
      simp only [test,Option.isSome_some,if_true] at dep
      cases d with
      | zero => omega
      | succ d =>
        have down : P.depth t (P.edge (t+1) s (a j)) ≤ d := by cases (a j) <;> omega
        simpa [skip,run,test,hn,follow,hr,entry] using ih _ d (rec (a j)) down

theorem compress [Fintype S] (hn : 0 < n) {t d : ℕ} {s : S} (dep : P.depth t s ≤ d) :
    ∃ m : Report n (slots d (Fintype.card S)), ∀ a, decode d m a = P.run out a t s := by
  obtain ⟨name,rows,ok⟩ := P.rows_exist out _ (P.count dep) ⟨0,hn⟩
  exact ⟨(P.skip out name t s,rows),P.replay out name rows ⟨0,hn⟩ t s d ok dep⟩

#print axioms alphabet
#print axioms compress
end Plan
end Adaptive
