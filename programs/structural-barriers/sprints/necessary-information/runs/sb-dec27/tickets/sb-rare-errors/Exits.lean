import Splice

/-! Sound exit menus and a double count of preceding table gates.
A prediction at a hypothetical exit is invariant under all changes
inside its proposed mask. Its correctness needs the actual exit. -/

namespace SoundScan
open PartialRead FullRead Finset
open scoped Classical
noncomputable section

variable {n s L : ℕ} {V : Type} (P : Paths n L s (Addr n) V)

def before (x : Table n) (i : Addr n) (v : V) :=
  arrive P x i v ∧ P.rank v ∉ P.A x i

def outside (v w : V) (x y : Table n) := ∀ j, j ∉ P.read w \ P.read v → x j = y j

def acceptsFrom (v w : V) (x : Table n) (i : Addr n) :=
  ∃ y, outside P v w x y ∧ P.rank w ∉ P.H y i ∧
    P.visit y i (P.rank w) = w ∧ P.answer y i = true

lemma move {x y : Table n} {i : Addr n} {v w : V}
    (same : outside P v w x y) (h : before P x i v) : before P y i v := by
  have prev : ∀ j ∈ P.read v, x j = y j := fun j hj =>
    same j (fun bad => (mem_sdiff.mp bad).2 hj)
  have a := (P.prior x y i _ h.1.1 h.1.2.1 (by rw [h.1.2.2]; exact prev)).2.2
  exact ⟨preserves P h.1 prev,(a _ le_rfl).not.mpr h.2⟩

def offer (v w : V) : Assertion (Addr n) where
  mask := P.read w \ P.read v
  cells := fun x => (P.read w \ P.read v).filter fun i => before P x i v ∧ acceptsFrom P v w x i
  inside := fun _ _ hi => (mem_filter.mp hi).1
  stable := by
    intro x y eq
    have rev : outside P v w y x := fun j hj => (eq j hj).symm
    ext i
    have prior : before P x i v ↔ before P y i v :=
      ⟨move P eq,move P rev⟩
    have later : acceptsFrom P v w x i ↔ acceptsFrom P v w y i := by
      constructor
      · rintro ⟨z,h,rest⟩
        exact ⟨z,fun j hj => (rev j hj).trans (h j hj),rest⟩
      rintro ⟨z,h,rest⟩
      exact ⟨z,fun j hj => (eq j hj).trans (h j hj),rest⟩
    simp only [mem_filter,prior,later]

def paid (x : Table n) (v : V) := (offer P v (P.leave x v)).cells x

theorem actual (x : Table n) (v : V) (i : Addr n) (h : i ∈ paid P x v) :
    P.answer x i = true := by
  obtain ⟨_,⟨a,table⟩,y,out,ok,reach,yes⟩ := mem_filter.mp h
  have seg := P.segment x i _ a.1 a.2.1 table
  dsimp only at seg
  rw [a.2.2] at seg
  obtain ⟨_,le,valid,here,_⟩ := seg
  exact (P.later _ _ _ _ le valid ok (here.trans reach.symm) (by
    rw [here]
    exact fun j hj => out j (fun bad => hj (mem_sdiff.mp bad).1))).trans yes

def interval (k : ℕ) (x : Table n) (i : Addr n) :=
  Ico (P.p x i - 2^(n-k)) (P.p x i) \ P.H x i

theorem prior_gate (k : ℕ) (x : Table n) (i : Addr n)
    (live : P.live x i) (yes : P.answer x i = true) (late : ¬ P.early k x i)
    (a : ℕ) (ha : a ∈ interval P k x i) : i ∈ paid P x (P.visit x i a) := by
  obtain ⟨inside,ok⟩ := mem_sdiff.mp ha
  obtain ⟨lo,hi⟩ := mem_Ico.mp inside
  have hp := P.pivot x i live
  have quiet : ∀ y ∈ P.A x i, a ≤ y → P.p x i < y := by
    intro y hy le
    have ne : y ≠ P.p x i := fun eq => hp.2 (eq ▸ hy)
    by_contra! lt
    exact late ⟨live,Or.inr ⟨y,hy,lt_of_le_of_ne lt ne,by omega⟩⟩
  have table : a ∉ P.A x i := fun h => (not_lt.mpr hi.le) (quiet _ h le_rfl)
  obtain ⟨lt,_,valid,reach,last,_⟩ := P.segment x i a (by omega) ok table
  have endRank : P.p x i < P.rank (P.leave x (P.visit x i a)) := by
    rcases last with e|h
    · exact hp.1.trans_eq e.symm
    exact quiet _ h lt.le
  refine mem_filter.mpr ⟨mem_sdiff.mpr ⟨?_,(P.seen x i live a ok).not.mpr (not_lt.mpr hi.le)⟩,
    ?_,x,fun _ _ => rfl,valid,reach,yes⟩
  · rw [← reach]
    exact (P.seen x i live _ valid).mpr endRank
  unfold before arrive
  rw [P.ranked x i a (by omega) ok]
  exact ⟨⟨by omega,ok,rfl⟩,table⟩

variable [Fintype V]

def exits := univ.image fun vw : V × V => offer P vw.1 vw.2

theorem exit_count : (exits P).card ≤ Fintype.card V * Fintype.card V :=
  card_image_le.trans (by rw [card_univ,Fintype.card_prod])

def lateSet (k : ℕ) (x : Table n) :=
  univ.filter fun i => P.answer x i = true ∧ ¬ P.early k x i

theorem late_count (G : Sound P) (k : ℕ) (x : Table n) (ok : x ∉ failures (exits P) 0 n) :
    (2^(n-k)-s)*(lateSet P k x).card ≤ 6*n*Fintype.card V := by
  have cost (v) : (paid P x v).card ≤ 6*n := by
    have sub : offer P v (P.leave x v) ∈ exits P :=
      mem_image.mpr ⟨(v,P.leave x v),mem_univ _,rfl⟩
    have bound := Assertion.safe _ ok sub (fun i hi => G.trueBit _ _ (actual P x v i hi))
    exact bound.le.trans (by omega)
  let J := lateSet P k x
  have load (i) (hi : i ∈ J) :
      2^(n-k)-s ≤ ∑ v, if i ∈ paid P x v then 1 else 0 := by
    obtain ⟨yes,late⟩ := (mem_filter.mp hi).2
    have live := G.live _ _ yes
    have lower : 2^(n-k) ≤ P.p x i :=
      le_of_not_gt fun lt => late ⟨live,Or.inl lt⟩
    have le : 2^(n-k)-s ≤ (interval P k x i).card := by
      have bound := le_card_sdiff (P.H x i) (Ico (P.p x i - 2^(n-k)) (P.p x i))
      rw [Nat.card_Ico] at bound
      apply le_trans _ bound
      have := P.holes x i
      omega
    rw [← sum_filter,sum_const,nsmul_eq_mul,Nat.cast_id,mul_one]
    apply le.trans
    apply card_le_card_of_injOn (P.visit x i)
    · exact fun a ha => mem_filter.mpr ⟨mem_univ _,prior_gate P _ _ _ live yes late a ha⟩
    intro a ha b hb e
    have rank (u) (hu : u ∈ interval P k x i) : P.rank (P.visit x i u) = u :=
      P.ranked x i _ (((mem_Ico.mp (mem_sdiff.mp hu).1).2.trans (P.pivot x i live).1).le)
        (mem_sdiff.mp hu).2
    exact (rank a ha).symm.trans ((congrArg P.rank e).trans (rank b hb))
  have bound := sum_le_sum (s := J) load
  rw [sum_const,nsmul_eq_mul,Nat.cast_id,Nat.mul_comm, sum_comm] at bound
  apply bound.trans
  rw [Nat.mul_comm (6*n),← card_univ (α := V),← Nat.cast_id (card univ),← nsmul_eq_mul]
  refine sum_le_card_nsmul _ _ _ fun v _ => ?_
  rw [← sum_filter,sum_const,nsmul_eq_mul,Nat.cast_id,mul_one]
  exact (card_le_card fun _ hi => (mem_filter.mp hi).2).trans (cost v)

#print axioms late_count
end
end SoundScan
