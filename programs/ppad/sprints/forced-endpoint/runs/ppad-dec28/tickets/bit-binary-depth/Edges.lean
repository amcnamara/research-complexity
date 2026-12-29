import Rows

namespace BinaryDepth
open HiddenRows PrivateWiring

def L (n : ℕ) := 4*n+12
def V (n i : ℕ) := 2*n+12+2*i

@[ext] structure Acc where
  r : Bool
  w : Bool
  b : Bool

abbrev Bank := ℕ → Acc
def blank : Acc := ⟨false,false,false⟩

def readC (c : Clock) (j : ℕ) := c (j-1)

def output (n : ℕ) (x : Chain) (i t : ℕ) :=
  decide (V n i ≤ t) && parity (dataAt x (n+2)) (i+1)

def sync (n : ℕ) (x : Chain) (i t : ℕ) :=
  (rowsAt x t i).x ^^ (if i = 0 then false else output n x (i-1) t)

def accAt (n : ℕ) (x : Chain) (i t : ℕ) : Acc :=
  ⟨output n x i t,output n x i (t-2),sync n x i (t-1)⟩

def bankAt (n : ℕ) (x : Chain) (t : ℕ) : Bank :=
  fun i => if i < n then accAt n x i t else blank

def incomingBit (u : Rows) (v : Bank) (i : ℕ) (fw : Bool) :=
  if fw then (u i).x ^^ (if i = 0 then false else (v (i-1)).r)
  else (u i).z ^^ (if i = 0 then false else (v (i-1)).w)

def step (j : ℕ) (c : Clock) (v : Acc) (fw b : Bool) : Acc :=
  if fw then ⟨v.b && readC c (j-1), v.b && readC c (j+1), b⟩
  else ⟨v.r && readC c (j+1), v.w && readC c (j+3), b⟩

def advance (n : ℕ) (c : Clock) (u : Rows) (v : Bank) (fw : Bool) : Bank :=
  fun i => if i < n then step (V n i) c (v i) fw (incomingBit u v i fw) else blank

theorem syncStable {n i t : ℕ} {x : Chain} (valid : ok n x) (late : V n i ≤ t+1) :
    sync n x i (t-1) = parity (dataAt x (n+2)) (i+1) := by
  unfold V at late
  rw [sync,settled valid (by omega),parity]
  cases i with
  | zero => rfl
  | succ i =>
    have earlier : V n i ≤ t-1 := by unfold V; omega
    simp [output,earlier]

theorem accumulate {n : ℕ} (i t : ℕ) {x : Chain} (valid : ok n x) :
    step (V n i) (time t) (accAt n x i t) true (sync n x i t) = accAt n x i (t+1) ∧
    step (V n i) (time (t+1)) (accAt n x i (t+1)) false (sync n x i (t-1)) =
      accAt n x i t := by
  have bound : 2 ≤ V n i := by unfold V; omega
  have forced := syncStable (i := i) (t := t) valid
  constructor <;> apply Acc.ext <;> try rfl
  all_goals
    cases val : parity (dataAt x (n+2)) (i+1) <;>
      cases bit : sync n x i (t-1) <;>
      apply Bool.eq_iff_iff.mpr <;>
      simp [step,readC,accAt,output,time,bit,val] at forced ⊢ <;> omega

theorem stepIff (c d : Clock) (v w a b : Acc) (j : ℕ) (f g : Bool)
    (next : step j c a true f = b) (prev : step j d b false g = a) :
    (step j c v true f = w ∧ step j d w false g = v) ↔ v = a ∧ w = b := by
  constructor
  · rintro ⟨h,k⟩
    have vEq : v.b = g := (congrArg Acc.b k).symm
    have e : v.b = a.b := vEq.trans (congrArg Acc.b prev)
    have wb : w = b := by rw [← h]; simpa only [step,if_true,e] using next
    exact ⟨by rw [← k,wb,prev],wb⟩
  · rintro ⟨rfl,rfl⟩
    exact ⟨next,prev⟩

theorem incomingPair (n i t : ℕ) (x : Chain) (v w : Bank) (lt : i < n)
    (previous : i ≠ 0 → v (i-1) = bankAt n x t (i-1) ∧ w (i-1) = bankAt n x (t+1) (i-1)) :
    incomingBit (rowsAt x t) v i true = sync n x i t ∧
    incomingBit (rowsAt x (t+1)) w i false = sync n x i (t-1) := by
  by_cases h : i = 0
  · simp [incomingBit,sync,h,delayed]
  · obtain ⟨a,b⟩ := previous h
    simp [incomingBit,sync,h,a,b,delayed,bankAt,show i-1 < n by omega,accAt,
      show t+1-2 = t-1 by omega]

theorem bankPair {n : ℕ} {x : Chain} (valid : ok n x) (i t : ℕ) (v w : Bank)
    (previous : i ≠ 0 → v (i-1) = bankAt n x t (i-1) ∧ w (i-1) = bankAt n x (t+1) (i-1)) :
    (advance n (time t) (rowsAt x t) v true i = w i ∧
    advance n (time (t+1)) (rowsAt x (t+1)) w false i = v i) ↔
    v i = bankAt n x t i ∧ w i = bankAt n x (t+1) i := by
  by_cases lt : i < n
  · obtain ⟨f,g⟩ := incomingPair n i t x v w lt previous
    simp only [advance,bankAt,if_pos lt,f,g]
    exact stepIff _ _ _ _ _ _ _ _ _ (accumulate i t valid).1 (accumulate i t valid).2
  · simp [advance,lt,bankAt,eq_comm,and_comm]

theorem bankIff {n : ℕ} {x : Chain} (valid : ok n x) (t : ℕ) (v w : Bank) :
    (advance n (time t) (rowsAt x t) v true = w ∧
    advance n (time (t+1)) (rowsAt x (t+1)) w false = v) ↔
    v = bankAt n x t ∧ w = bankAt n x (t+1) := by
  simp only [funext_iff,← forall_and]
  constructor
  · intro h i
    induction i with
    | zero => exact (bankPair valid 0 t v w (by simp)).mp (h 0)
    | succ i ih => exact (bankPair valid (i+1) t v w (fun _ => ih)).mp (h _)
  · exact fun h i => (bankPair valid i t v w (fun _ => h _)).mpr (h i)

@[ext] structure Vertex where
  c : Clock
  rows : Rows
  bank : Bank

def propMap (n : ℕ) (x : Chain) (v : Vertex) (fw : Bool) : Vertex :=
  ⟨if fw then tick (L n) v.c else back (L n) v.c,
   transfer n x v.c v.rows fw, advance n v.c v.rows v.bank fw⟩

def stateAt (n : ℕ) (x : Chain) (t : ℕ) : Vertex :=
  ⟨time t,rowsAt x t,bankAt n x t⟩

def zero : Vertex := ⟨fun _ => false,fun _ => off,fun _ => blank⟩

theorem edge {n : ℕ} {x : Chain} (valid : ok n x) (v w : Vertex) :
    (propMap n x v true = w ∧ propMap n x w false = v) ↔
      ∃ t < L n, v = stateAt n x t ∧ w = stateAt n x (t+1) := by
  have pos : 0 < L n := by unfold L; omega
  constructor
  · rintro ⟨h,g⟩
    obtain ⟨t,lt,c,d⟩ := (clock_edges (L n) pos v.c w.c).mp
      ⟨congrArg Vertex.c h,congrArg Vertex.c g⟩
    have h₁ := congrArg Vertex.rows h
    have g₁ := congrArg Vertex.rows g
    simp only [propMap,c,d] at h₁ g₁
    obtain ⟨a,b⟩ := (rowsIff n t v.rows w.rows valid).mp ⟨h₁,g₁⟩
    have h₂ := congrArg Vertex.bank h
    have g₂ := congrArg Vertex.bank g
    simp only [propMap,c,d,a,b] at h₂ g₂
    obtain ⟨r,s⟩ := (bankIff valid t v.bank w.bank).mp ⟨h₂,g₂⟩
    exact ⟨t,lt,Vertex.ext c a r,Vertex.ext d b s⟩
  · rintro ⟨t,lt,rfl,rfl⟩
    obtain ⟨c,d⟩ := next_time (L n) t lt
    obtain ⟨a,b⟩ := (rowsIff n t _ _ valid).mpr ⟨rfl,rfl⟩
    obtain ⟨r,s⟩ := (bankIff valid t _ _).mpr ⟨rfl,rfl⟩
    exact ⟨Vertex.ext c a r,Vertex.ext d b s⟩

theorem stateZero {n : ℕ} {x : Chain} (valid : ok n x) : stateAt n x 0 = zero := by
  have no (i : ℕ) : output n x i 0 = false := by simp [output,V]
  apply Vertex.ext
  · funext i; simp [stateAt,time,zero]
  · exact initial n valid
  · funext i
    simp [stateAt,zero,bankAt,accAt,no,sync,initial n valid,off,blank]

theorem backZero (n : ℕ) (x : Chain) : propMap n x zero false = zero := by
  have q (h i : ℕ) (a : Chain) :
      reply n (probeAt n zero.c zero.rows false i h) a = (false,false) := by
    induction a with
    | nil => rfl
    | cons e a ih =>
      rw [reply]
      split
      · simp [probeAt,dat,tm,zero,off]
      · exact ih
  apply Vertex.ext
  · funext i; simp [propMap,zero,back]
  · funext i
    change transfer n x zero.c zero.rows false i = off
    simp only [transfer,signals,q]
    rfl
  · funext i
    simp [propMap,zero,advance,step,blank,off,incomingBit]

theorem distinct {n t u : ℕ} {x : Chain} (eq : stateAt n x t = stateAt n x u) : t = u := by
  have a := congrFun (congrArg Vertex.c eq) t
  have b := congrFun (congrArg Vertex.c eq) u
  simp [stateAt,time] at a b
  omega

def source (n : ℕ) (x : Chain) : Prop :=
  propMap n x zero false = zero ∧ propMap n x zero true ≠ zero ∧
    propMap n x (propMap n x zero true) false = zero

theorem sourceOK {n : ℕ} {x : Chain} (valid : ok n x) : source n x := by
  have pos : 0 < L n := by unfold L; omega
  obtain ⟨a,b⟩ := (edge valid zero (stateAt n x 1)).mpr ⟨0,pos,(stateZero valid).symm,rfl⟩
  exact ⟨backZero n x,fun e => Nat.one_ne_zero
    (distinct (a.symm.trans (e.trans (stateZero valid).symm))),by rw [a,b]⟩

def endpoint (n : ℕ) (x : Chain) (v : Vertex) : Prop :=
  v ≠ zero ∧ ¬ (propMap n x (propMap n x v true) false = v ↔
                propMap n x (propMap n x v false) true = v)

theorem uniqueEnd {n : ℕ} {x : Chain} (valid : ok n x) (v : Vertex) :
    endpoint n x v ↔ v = stateAt n x (L n) := by
  have h0 := stateZero valid
  have incoming : ∀ j, 0 < j → j ≤ L n →
      propMap n x (propMap n x (stateAt n x j) false) true = stateAt n x j := by
    rintro (_|j) hj le
    · omega
    · obtain ⟨f,g⟩ := (edge valid (stateAt n x j) (stateAt n x (j+1))).mpr ⟨j,le,rfl,rfl⟩
      rw [g,f]
  constructor
  · rintro ⟨other,one⟩
    by_cases out : propMap n x (propMap n x v true) false = v
    · obtain ⟨t,lt,rfl,_⟩ := (edge valid v _).mp ⟨rfl,out⟩
      have pos : 0 < t := Nat.pos_of_ne_zero (by intro e; subst t; exact other h0)
      exact False.elim (one (iff_of_true out (incoming t pos lt.le)))
    · have inc : propMap n x (propMap n x v false) true = v := by
        by_contra bad
        exact one (iff_of_false out bad)
      obtain ⟨t,lt,_,rfl⟩ := (edge valid _ v).mp ⟨inc,rfl⟩
      have last : t+1 = L n := by
        by_contra diff
        have step : t+1 < L n := by omega
        obtain ⟨f,g⟩ := (edge valid (stateAt n x (t+1)) (stateAt n x (t+2))).mpr
          ⟨t+1,step,rfl,rfl⟩
        exact out (by rw [f,g])
      rw [last]
  · rintro rfl
    have pos : 0 < L n := by unfold L; omega
    constructor
    · intro eq
      have bad := distinct (eq.trans h0.symm)
      omega
    · intro both
      have out := both.mpr (incoming _ pos (Nat.le_refl _))
      obtain ⟨t,lt,eq,_⟩ := (edge valid _ _).mp ⟨rfl,out⟩
      have bad := distinct eq
      omega

def firstBit (n : ℕ) (v : Vertex) := (v.bank (n-1)).r

theorem lastParity {n : ℕ} (pos : 0 < n) {x : Chain} (valid : ok n x) :
    firstBit n (stateAt n x (L n)) = decide (x.length % 2 = 1) := by
  have t : V n (n-1) ≤ L n := by unfold V L; omega
  simp [firstBit,stateAt,bankAt,show n-1 < n by omega,accAt,output,t,
    show n-1+1 = n by omega,finalBit x valid.1]

#print axioms edge
#print axioms sourceOK
#print axioms uniqueEnd
#print axioms lastParity
end BinaryDepth
