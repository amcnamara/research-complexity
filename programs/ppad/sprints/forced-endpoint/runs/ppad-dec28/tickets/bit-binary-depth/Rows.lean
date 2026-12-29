import Adversary
import Clock
import Graph

/-! Binary data and control coordinates for binary.md.
Rows, including their spares, are zero-based. The clock also starts at index zero. -/
namespace BinaryDepth
open HiddenRows Finset PrivateWiring

@[ext] structure Signals where
  y : Bool
  h0 : Bool
  h2 : Bool
  h4 : Bool

@[ext] structure Row where
  x : Bool
  z : Bool
  s : Signals

abbrev Rows := ℕ → Row

def quiet : Signals := ⟨false,false,false,false⟩
def off : Row := ⟨false,false,quiet⟩
def F (j : ℕ) := 2*j+2

def onRow (A D U t : ℕ) : Row :=
  ⟨decide (U ≤ t), decide (U+2 ≤ t),
    ⟨decide (A+1 ≤ t),decide (D ≤ t+1 ∧ t+1 < U),
     decide (D+2 ≤ t+1 ∧ t+1 < U+2),decide (D+4 ≤ t+1 ∧ t+1 < U+4)⟩⟩

def rowsAt : Chain → ℕ → Rows
  | [], _, _ => off
  | e::x,t,i => if i = e.row then onRow (F (birth x)) (F e.early) (F e.late) t
                else rowsAt x t i

def dat (n : ℕ) (c : Clock) (v : Rows) (fw : Bool) (j : ℕ) :=
  if j = n then c (if fw then 5 else 7) else if fw then (v j).x else (v j).z

def tm (c : Clock) (fw : Bool) (h u : ℕ) :=
  c (2*u+h+(if fw then 0 else 2)-1)

def probeAt (n : ℕ) (c : Clock) (v : Rows) (fw : Bool) (i h : ℕ) : Q :=
  ⟨i,dat n c v fw,tm c fw h,fun _ => true⟩

def signals (n : ℕ) (x : Chain) (c : Clock) (v : Rows) (fw : Bool) (i : ℕ) : Signals :=
  let r := fun h => reply n (probeAt n c v fw i h) x
  ⟨(r 0).1,(r 0).2,(r 2).2,(r 4).2⟩

def write (v : Row) (fw : Bool) (s : Signals) : Row :=
  if fw then ⟨v.s.y && !v.s.h0, v.s.y && !v.s.h2, s⟩
  else ⟨v.x && !v.s.h2, v.z && !v.s.h4, s⟩

def transfer (n : ℕ) (x : Chain) (c : Clock) (v : Rows) (fw : Bool) : Rows :=
  fun i => write (v i) fw (signals n x c v fw i)

theorem writeIff (v w a b : Row)
    (next : write a true b.s = b) (prev : write b false a.s = a) :
    (write v true b.s = w ∧ write w false a.s = v) ↔ v = a ∧ w = b := by
  constructor
  · rintro ⟨f,g⟩
    have h : v.s = a.s := (congrArg Row.s g).symm
    have wb : w = b := by
      rw [← f]
      simpa only [write,if_true,h] using next
    exact ⟨by rw [← g,wb,prev],wb⟩
  · rintro ⟨rfl,rfl⟩
    exact ⟨next,prev⟩

theorem onWrites (A D U t : ℕ) (d : D ≤ A) (a : A+2 ≤ U) :
    write (onRow A D U t) true (onRow A D U (t+1)).s = onRow A D U (t+1) ∧
    write (onRow A D U (t+1)) false (onRow A D U t).s = onRow A D U t := by
  constructor <;> apply Row.ext <;> try rfl
  all_goals apply Bool.eq_iff_iff.mpr; simp [write,onRow]; omega

theorem notUsed {x : Chain} {i : ℕ} (free : i ∉ used x) (t : ℕ) : rowsAt x t i = off := by
  induction x with
  | nil => rfl
  | cons e x ih =>
    simp only [used,mem_insert,not_or] at free
    rw [rowsAt,if_neg free.1,ih free.2.2]

theorem noSignal (n : ℕ) (v : Rows) (fw : Bool) (c : Clock)
    {x : Chain} {i : ℕ} (free : i ∉ used x) : signals n x c v fw i = quiet := by
  have r (h : ℕ) := inactive n (probeAt n c v fw i h) x free
  simp [signals,r,quiet]

theorem other {e : Entry} {i : ℕ} (ne : i ≠ e.row) (n : ℕ) (x : Chain) (v : Rows)
    (fw : Bool) (c : Clock) :
    signals n (e::x) c v fw i = signals n x c v fw i := by
  simp only [signals,reply,probeAt,if_neg ne]

theorem parentRead (n t : ℕ) (v : Rows) {x : Chain} (valid : ok n x)
    (agree : ∀ i ∈ used x, v i = rowsAt x t i) (fw : Bool) :
    dat n (time t) v fw (parent n x) =
      decide (F (birth x) + (if fw then 0 else 2) ≤ t) := by
  cases x with
  | nil => cases fw <;> simp [dat,time,parent,F,birth,decide_eq_decide] <;> omega
  | cons e x =>
    have lt : e.row < n := valid.1.2.1
    cases fw <;> simp [dat,parent,lt.ne,agree e.row (by simp [used]),rowsAt,birth,onRow]

theorem timeRead {d u : ℕ} (p : 1 ≤ d) (ord : d < u) (h t : ℕ) (fw : Bool) :
    (tm (time t) fw h d ^^ tm (time t) fw h u) =
    decide (F d+h ≤ (if fw then t+1 else t-1)+1 ∧ (if fw then t+1 else t-1)+1 < F u+h) := by
  cases fw <;> apply Bool.eq_iff_iff.mpr <;> simp [tm,time,F] <;> omega

theorem produce (n t : ℕ) (v : Rows) {e : Entry} {x : Chain}
    (valid : ok n (e::x)) (agree : ∀ i ∈ used x, v i = rowsAt x t i)
    (spare : v e.spare = off) (fw : Bool) :
    signals n (e::x) (time t) v fw e.row =
      (onRow (F (birth x)) (F e.early) (F e.late) (if fw then t+1 else t-1)).s := by
  obtain ⟨⟨tail,_,sp,_,_,_,p,ord,_,_⟩,ok',_⟩ := valid
  have first := parentRead n t v ⟨tail,ok'⟩ agree fw
  have zero : dat n (time t) v fw e.spare = false := by simp [dat,sp.ne,spare,off]
  simp only [signals,reply,probeAt,if_pos rfl,onRow,first,zero,Bool.xor_false,
    Bool.and_true,timeRead p ord]
  cases fw <;> simp [F,decide_eq_decide]
  omega

def pair (n : ℕ) (x : Chain) (t : ℕ) (v w : Rows) (i : ℕ) : Prop :=
  transfer n x (time t) v true i = w i ∧ transfer n x (time (t+1)) w false i = v i

theorem zeroPair {n t i : ℕ} {x : Chain} (v w : Rows)
    (a : signals n x (time t) v true i = quiet)
    (b : signals n x (time (t+1)) w false i = quiet) :
    pair n x t v w i ↔ v i = off ∧ w i = off := by
  unfold pair transfer
  rw [a,b]
  exact writeIff _ _ off off rfl rfl

def atPair (x : Chain) (t : ℕ) (v w : Rows) (i : ℕ) : Prop :=
  v i = rowsAt x t i ∧ w i = rowsAt x (t+1) i

theorem usedPair (n t : ℕ) (v w : Rows) {x : Chain} (valid : ok n x) :
    (∀ i ∈ used x, pair n x t v w i) ↔ ∀ i ∈ used x, atPair x t v w i := by
  induction x with
  | nil => simp [used]
  | cons e x ih =>
    have tail : ok n x := ⟨valid.1.1,valid.2.1⟩
    obtain ⟨_,_,_,ne,free,spare,_,_,later,_⟩ := valid.1
    have old : (∀ i ∈ used x, pair n (e::x) t v w i) ↔
        ∀ i ∈ used x, atPair (e::x) t v w i := by
      have switch (i : ℕ) (hi : i ∈ used x) : i ≠ e.row := fun h => free (h ▸ hi)
      have eq1 (i : ℕ) (hi : i ∈ used x) :
          pair n (e::x) t v w i ↔ pair n x t v w i := by
        simp only [pair,transfer,other (switch i hi)]
      have eq2 (i : ℕ) (hi : i ∈ used x) :
          atPair (e::x) t v w i ↔ atPair x t v w i := by
        simp only [atPair,rowsAt,if_neg (switch i hi)]
      exact ⟨fun h i hi => (eq2 i hi).mpr ((ih tail).mp
        (fun j hj => (eq1 j hj).mp (h j hj)) i hi),fun h i hi =>
        (eq1 i hi).mpr ((ih tail).mpr (fun j hj => (eq2 j hj).mp (h j hj)) i hi)⟩
    have sp : pair n (e::x) t v w e.spare ↔ atPair (e::x) t v w e.spare := by
      simp only [atPair,rowsAt,if_neg ne.symm,notUsed spare]
      apply zeroPair <;> rw [other ne.symm,noSignal _ _ _ _ spare]
    have fresh (rest : ∀ i ∈ used x, atPair (e::x) t v w i)
        (zero : atPair (e::x) t v w e.spare) :
        pair n (e::x) t v w e.row ↔ atPair (e::x) t v w e.row := by
      have prev (i : ℕ) (hi : i ∈ used x) : atPair x t v w i := by
        have neq : i ≠ e.row := fun h => free (h ▸ hi)
        simpa only [atPair,rowsAt,if_neg neq] using rest i hi
      simp only [atPair,rowsAt,if_neg ne.symm,notUsed spare] at zero
      have f := produce n t v valid (fun i hi => (prev i hi).1) zero.1 true
      have g := produce n (t+1) w valid (fun i hi => (prev i hi).2) zero.2 false
      simp only [if_true,Bool.false_eq_true,if_false,Nat.add_sub_cancel] at f g
      simp only [pair,transfer,atPair,rowsAt,if_pos rfl,f,g]
      have e₁ : F e.early ≤ F (birth x) := by have := valid.2.2; unfold F; omega
      have e₂ : F (birth x)+2 ≤ F e.late := by unfold F; omega
      exact writeIff _ _ _ _ (onWrites _ _ _ _ e₁ e₂).1 (onWrites _ _ _ _ e₁ e₂).2
    simp only [used,forall_mem_insert]
    exact ⟨fun ⟨h,s,r⟩ => ⟨(fresh (old.mp r) (sp.mp s)).mp h,sp.mp s,old.mp r⟩,
      fun ⟨h,s,r⟩ => ⟨(fresh r s).mpr h,sp.mpr s,old.mpr r⟩⟩

theorem rowsIff (n t : ℕ) (v w : Rows) {x : Chain} (valid : ok n x) :
    (transfer n x (time t) v true = w ∧ transfer n x (time (t+1)) w false = v) ↔
      v = rowsAt x t ∧ w = rowsAt x (t+1) := by
  have all : (∀ i, pair n x t v w i) ↔ ∀ i, atPair x t v w i := by
    have out (i : ℕ) (free : i ∉ used x) : pair n x t v w i ↔ atPair x t v w i := by
      simp only [atPair,notUsed free]
      apply zeroPair <;> exact noSignal _ _ _ _ free
    exact ⟨fun h i => if hi : i ∈ used x then
      (usedPair n t v w valid).mp (fun j _ => h j) i hi else (out i hi).mp (h i),
      fun h i => if hi : i ∈ used x then
      (usedPair n t v w valid).mpr (fun j _ => h j) i hi else (out i hi).mpr (h i)⟩
  simpa only [pair,atPair,forall_and,← funext_iff] using all

theorem delayed (x : Chain) (t i : ℕ) :
    (rowsAt x (t+1) i).z = (rowsAt x (t-1) i).x := by
  induction x with
  | nil => rfl
  | cons e x ih =>
    rw [rowsAt,rowsAt]
    split
    · simp [onRow,F,decide_eq_decide]; omega
    · exact ih

theorem settled {n : ℕ} {x : Chain} (valid : ok n x) {t : ℕ} (ht : 2*n+6 ≤ t) (i : ℕ) :
    (rowsAt x t i).x = dataAt x (n+2) i := by
  induction x with
  | nil => rfl
  | cons e x ih =>
    rw [rowsAt,dataAt]
    split
    · obtain ⟨_,_,_,_,_,_,_,_,_,cap⟩ := valid.1
      simp [onRow,F,cap,show 2*e.late+2 ≤ t by omega]
    · exact ih ⟨valid.1.1,valid.2.1⟩

theorem initial (n : ℕ) : ∀ {x : Chain}, ok n x → rowsAt x 0 = fun _ => off := by
  intro x valid
  funext i
  induction x with
  | nil => rfl
  | cons e x ih =>
    rw [rowsAt]
    split
    · simp [onRow,off,quiet,F,show ¬ 2*e.early+2 ≤ 1 by omega]
    · exact ih ⟨valid.1.1,valid.2.1⟩

#print axioms rowsIff
end BinaryDepth
