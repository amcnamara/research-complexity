import Edges

namespace BinaryDepth
open HiddenRows PrivateWiring Finset

def fits (n : ℕ) (v : Vertex) : Prop :=
  (∀ j, L n ≤ j → v.c j = false) ∧
  (∀ i, n ≤ i → v.rows i = off ∧ v.bank i = blank)

theorem freeAbove {n : ℕ} {x : Chain} (valid : ok n x) (i : ℕ) (hi : n ≤ i) :
    i ∉ used x := by
  induction x with
  | nil => simp [used]
  | cons e x ih =>
    have r : e.row < n := valid.1.2.1
    have s : e.spare < n := valid.1.2.2.1
    have tail := ih ⟨valid.1.1,valid.2.1⟩
    simp only [used,mem_insert,not_or]
    exact ⟨by omega,by omega,tail⟩

theorem fitsAt {n t : ℕ} {x : Chain} (valid : ok n x) (ht : t ≤ L n) :
    fits n (stateAt n x t) := by
  constructor
  · intro j hj
    simp [stateAt,time,show ¬ j < t by omega]
  · intro i hi
    simp [stateAt,bankAt,notUsed (freeAbove valid i hi),Nat.not_lt.mpr hi]

theorem stays {n : ℕ} {x : Chain} (valid : ok n x) (v : Vertex) (h : fits n v) (fw : Bool) :
    fits n (propMap n x v fw) := by
  constructor
  · intro j hj
    cases fw <;> simp [propMap,PrivateWiring.tick,back,show ¬ j+1 < L n by omega,Nat.not_lt.mpr hj]
  · intro i hi
    have quietOut := noSignal n v.rows fw v.c (freeAbove valid i hi)
    simp only [propMap,advance,transfer,quietOut,(h.2 i hi).1,if_neg (Nat.not_lt.mpr hi)]
    cases fw <;> exact ⟨rfl,trivial⟩

inductive Block where | c | x | z | y | h0 | h2 | h4 | r | w | b
abbrev Address := Block × ℕ

def read : Address → Vertex → Bool
  | (.c,i),v => v.c i
  | (.x,i),v => (v.rows i).x
  | (.z,i),v => (v.rows i).z
  | (.y,i),v => (v.rows i).s.y
  | (.h0,i),v => (v.rows i).s.h0
  | (.h2,i),v => (v.rows i).s.h2
  | (.h4,i),v => (v.rows i).s.h4
  | (.r,i),v => (v.bank i).r
  | (.w,i),v => (v.bank i).w
  | (.b,i),v => (v.bank i).b

def inside (n : ℕ) : Address → Prop
  | (.c,i) => i < L n
  | (_,i) => i < n

def two (f : Vertex → Bool) : Prop :=
  ∃ a b : Address, ∀ v w, read a v = read a w → read b v = read b w → f v = f w

def localTwo (n : ℕ) (f : Vertex → Bool) : Prop :=
  ∃ a b : Address, inside n a ∧ inside n b ∧ ∀ v w, fits n v → fits n w →
    read a v = read a w → read b v = read b w → f v = f w

theorem restrictAddress (n : ℕ) (a : Address) :
    ∃ b, inside n b ∧ ∀ v w, fits n v → fits n w → read b v = read b w → read a v = read a w := by
  by_cases h : inside n a
  · exact ⟨a,h,fun _ _ _ _ e => e⟩
  refine ⟨(.c,0),by simp [inside,L],?_⟩
  intro v w hv hw _
  obtain ⟨tag,i⟩ := a
  cases tag <;> simp only [inside,read,not_lt] at h ⊢
  · exact (hv.1 i h).trans (hw.1 i h).symm
  all_goals simp only [(hv.2 i h).1,(hv.2 i h).2,(hw.2 i h).1,(hw.2 i h).2]

theorem restrictTwo (n : ℕ) {f : Vertex → Bool} (h : two f) : localTwo n f := by
  obtain ⟨a,b,e⟩ := h
  obtain ⟨a',ha,ea⟩ := restrictAddress n a
  obtain ⟨b',hb,eb⟩ := restrictAddress n b
  exact ⟨a',b',ha,hb,fun v w hv hw x y => e v w (ea v w hv hw x) (eb v w hv hw y)⟩

def dataAddr (n : ℕ) (fw : Bool) (j : ℕ) : Address :=
  if j = n then (.c,if fw then 5 else 7) else if fw then (.x,j) else (.z,j)

theorem readD (n : ℕ) (fw : Bool) (j : ℕ) (v : Vertex) :
    read (dataAddr n fw j) v = dat n v.c v.rows fw j := by
  by_cases h : j = n <;> cases fw <;> simp [dataAddr,dat,h,read]

theorem localSignal (n i : ℕ) (x : Chain) (fw : Bool) (h : ℕ) (first : Bool) :
    two (fun v => let r := reply n (probeAt n v.c v.rows fw i h) x
                  if first then r.1 else r.2) := by
  induction x with
  | nil => exact ⟨(.c,0),(.c,0),fun _ _ _ _ => rfl⟩
  | cons e x ih =>
    by_cases hit : i = e.row
    · cases first
      · let addr (j : ℕ) : Address := (.c,2*j+h+(if fw then 0 else 2)-1)
        refine ⟨addr e.early,addr e.late,?_⟩
        intro v w a b
        simp only [addr,read] at a b
        simp only [probeAt,reply,tm,if_pos hit,Bool.false_eq_true,if_false,a,b]
      · refine ⟨dataAddr n fw (parent n x),dataAddr n fw e.spare,?_⟩
        intro v w a b
        rw [readD,readD] at a b
        simp only [probeAt,reply,if_pos hit,if_true,a,b]
    · simpa only [probeAt,reply,if_neg hit] using ih

theorem localMap (n : ℕ) (x : Chain) (fw : Bool) (o : Address) :
    localTwo n (fun v => read o (propMap n x v fw)) := by
  apply restrictTwo
  obtain ⟨tag,i⟩ := o
  cases tag with
  | c =>
    cases fw
    · refine ⟨(.c,i+1),(.c,i+1),?_⟩
      intro v w a _
      simp only [read] at a
      simp [read,propMap,back,a]
    · refine ⟨(.c,i-1),(.c,i-2),?_⟩
      intro v w a b
      simp only [read] at a b
      simp [read,propMap,PrivateWiring.tick,a,b]
  | y => cases fw <;> exact localSignal n i x _ 0 true
  | h0 => cases fw <;> exact localSignal n i x _ 0 false
  | h2 => cases fw <;> exact localSignal n i x _ 2 false
  | h4 => cases fw <;> exact localSignal n i x _ 4 false
  | x =>
    cases fw
    · refine ⟨(.x,i),(.h2,i),?_⟩
      intro v w a b
      simp only [read] at a b
      simp [read,propMap,transfer,write,a,b]
    · refine ⟨(.y,i),(.h0,i),?_⟩
      intro v w a b
      simp only [read] at a b
      simp [read,propMap,transfer,write,a,b]
  | z =>
    cases fw
    · refine ⟨(.z,i),(.h4,i),?_⟩
      intro v w a b
      simp only [read] at a b
      simp [read,propMap,transfer,write,a,b]
    · refine ⟨(.y,i),(.h2,i),?_⟩
      intro v w a b
      simp only [read] at a b
      simp [read,propMap,transfer,write,a,b]
  | r =>
    cases fw
    · refine ⟨(.r,i),(.c,V n i+1-1),?_⟩
      intro v w a b
      simp only [read] at a b
      by_cases h : i < n <;> simp only [read,propMap,advance,h,step,readC,a,b,
        Bool.false_eq_true,if_false,if_true]
    · refine ⟨(.b,i),(.c,V n i-1-1),?_⟩
      intro v w a b
      simp only [read] at a b
      by_cases h : i < n <;> simp only [read,propMap,advance,h,step,readC,a,b,if_false,if_true]
  | w =>
    cases fw
    · refine ⟨(.w,i),(.c,V n i+3-1),?_⟩
      intro v w a b
      simp only [read] at a b
      by_cases h : i < n <;> simp only [read,propMap,advance,h,step,readC,a,b,
        Bool.false_eq_true,if_false,if_true]
    · refine ⟨(.b,i),(.c,V n i+1-1),?_⟩
      intro v w a b
      simp only [read] at a b
      by_cases h : i < n <;> simp only [read,propMap,advance,h,step,readC,a,b,if_false,if_true]
  | b =>
    cases fw
    · refine ⟨(.z,i),(.w,i-1),?_⟩
      intro v w a b
      simp only [read] at a b
      by_cases h : i < n <;> simp [read,propMap,advance,step,incomingBit,h,a,b]
    · refine ⟨(.x,i),(.r,i-1),?_⟩
      intro v w a b
      simp only [read] at a b
      by_cases h : i < n <;> simp [read,propMap,advance,step,incomingBit,h,a,b]

#print axioms stays
#print axioms localMap
end BinaryDepth
