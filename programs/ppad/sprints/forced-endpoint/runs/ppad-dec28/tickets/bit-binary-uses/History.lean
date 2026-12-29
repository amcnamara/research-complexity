import Layers

/-!
An augmented observation gives all three tap bits in a row and, from
probe k+1 there, the entire status and non-pool names. Inactive taps
read as zero. Choice.pool permits disjoint physical pool assignments.
-/
namespace TwoUses
open Finset HiddenRows

inductive Signal
  | blank
  | data (s p : Pair)
  | guard (cut : Pair)

abbrev Book := Nat → Signal
abbrev Bits := Bool × Bool × Bool
abbrev Answer := Bits × Option Signal
abbrev History := List (Q × Answer)
abbrev Tree := History → Q

def tap (q : Q) (p : Pair) := q.data p.1 ^^ q.data p.2

def bits (q : Q) : Signal → Bits
  | .blank => (false,false,false)
  | .data s p => (tap q s,tap q p,false)
  | .guard p => (false,false,tap q p)

def observe (k : Nat) (w : Book) (l : Log) (q : Q) : Answer :=
  (bits q (w q.row), if k ≤ cost q.row l then some (w q.row) else none)

def logOf (h : History) : Log := h.map Prod.fst

inductive Plays (k : Nat) (tree : Tree) (w : Book) : History → Prop
  | nil : Plays k tree w []
  | step {h : History} (past : Plays k tree w h) :
      Plays k tree w ((tree h,observe k w (logOf h) (tree h))::h)

theorem lengthUnique {k : Nat} {tree : Tree} {w : Book} {h h' : History}
    (a : Plays k tree w h) (b : Plays k tree w h') (len : h.length = h'.length) :
    h = h' := by
  induction a generalizing h' with
  | nil => cases b <;> simp_all
  | step _ ih =>
    cases b with
    | nil => simp at len
    | step past =>
      rw [ih past (by simpa using len)]

def Compatible (k : Nat) (l : Log) (w w' : Book) :=
  ∀ q ∈ l, bits q (w q.row) = bits q (w' q.row) ∧
    (k < cost q.row l → w q.row = w' q.row)

theorem replay {k : Nat} {tree : Tree} {w w' : Book} {h : History}
    (plays : Plays k tree w h) (eq : Compatible k (logOf h) w w') :
    Plays k tree w' h := by
  induction plays with
  | nil => exact .nil
  | @step h _ ih =>
    change Compatible k (tree h :: logOf h) w w' at eq
    have sub : Compatible k (logOf h) w w' := by
      intro q hq
      obtain ⟨z,f⟩ := eq q (List.mem_cons_of_mem _ hq)
      refine ⟨z,fun c => f ?_⟩
      rw [cost]
      omega
    have top : observe k w (logOf h) (tree h) = observe k w' (logOf h) (tree h) := by
      obtain ⟨z,f⟩ := eq (tree h) (by simp)
      simp only [observe,z]
      split
      · rw [f (by simp [cost]; omega)]
      · rfl
    rw [top]
    exact .step (ih sub)

def put (w : Book) (i : Nat) (v : Signal) : Book :=
  fun a => if a = i then v else w a

theorem newRecord {k i : Nat} {w : Book} {l : Log} (v : Signal)
    (empty : w i = .blank) (light : cost i l ≤ k)
    (agree : ∀ q ∈ l, q.row = i → bits q .blank = bits q v) :
    Compatible k l w (put w i v) := by
  intro q hq
  by_cases e : q.row = i
  · rw [e]
    simp [put,empty,agree q hq e,Nat.not_lt_of_ge light]
  · simp [put,e]

def Free (u : Finset Nat) (w : Book) := ∀ i, i ∉ u → w i = .blank

def writeLayer : List Pair → List Cell → Book → Book
  | p::ps, x::xs, w => writeLayer ps xs (put w x.row (.data (p.1,x.left) (p.2,x.right)))
  | _, _, w => w

theorem records {n k : Nat} {tree : Tree} {w : Book} {h : History}
    {ps : List Pair} {rs : List Cell} {u v : Finset Nat}
    (layer : Place k n (logOf h) u ps rs v) (free : Free u w) (ok : Plays k tree w h) :
    Free v (writeLayer ps rs w) ∧ Plays k tree (writeLayer ps rs w) h := by
  induction layer generalizing w with
  | nil => exact ⟨free,ok⟩
  | @cons u v i a c p ps rs _ avail li _ _ ma _ _ mc _ ih =>
    rw [writeLayer]
    apply ih
    · intro j hj
      simp only [mem_insert,not_or] at hj
      simp [put,hj.2.2.1,free j hj.2.2.2]
    apply replay ok
    apply newRecord _ (free _ avail) li
    intro q hq row
    simp [bits,tap,ma q hq row,mc q hq row]

theorem playMore {k : Nat} {tree : Tree} {w : Book} {h : History}
    (ok : Plays k tree w h) (b : Nat) :
    ∃ t qs, Plays k tree w t ∧ t.length = h.length+b ∧
      logOf t = qs ++ logOf h ∧ qs.length = b := by
  induction b with
  | zero => exact ⟨h,[],ok,by simp,rfl,rfl⟩
  | succ b ih =>
    obtain ⟨t,qs,play,size,lg,ln⟩ := ih
    refine ⟨_,tree t::qs,.step play,by simp [size,Nat.add_assoc],?_,by simp [ln]⟩
    change tree t :: logOf t = _
    rw [lg]
    rfl

#print axioms lengthUnique
#print axioms replay
#print axioms records
#print axioms playMore
end TwoUses
