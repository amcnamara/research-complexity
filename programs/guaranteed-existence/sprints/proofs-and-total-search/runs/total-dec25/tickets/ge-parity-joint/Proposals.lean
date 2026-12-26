import Endpoint

/-! The two proposals and three views are shared within a key. Each
signed term reads just one reciprocal pointer in addition to the two
proposals. Even its log is allowed to depend on all earlier answers. -/
namespace Joint
open Residual Extra Agreement GroupsBound Finset
open scoped Classical
noncomputable section
variable {V : Type} {t q : ℕ}

abbrev Index (V : Type) (t : ℕ) := V × Bool × Group t
abbrev Record (V : Type) (t : ℕ) := Option V × Option V × Key t

variable (tag : V → Tag t) (s p : Pointer V t) (R T : Log V t) (v : V)

def record (x : Input t) : Record V t := (p v x,s v x,key tag s p v x)
def names (c : Record V t) := [tag (c.1.getD v),tag (c.2.1.getD v)]

def used (u : V) (b : Bool) (x : Input t) :=
  (R v x ∪ T v x) ∪ (if b then R u x else T u x)

def signed (c : Record V t) (l : Index V t) (x : Input t) : ℤ :=
  if record tag s p v x = c ∧ used R T v l.1 l.2.1 x = l.2.2
    then incidence s p x v l.1 l.2.1 else 0

theorem same_record {x y : Input t}
    (e : record tag s p v x = record tag s p v y) :
    Same (tag v) (names tag v (record tag s p v x)) x y := by
  simp only [record,key,Prod.mk.injEq] at e
  obtain ⟨a,b,h,m,n⟩ := e
  simp only [Same,names,record,List.forall_mem_cons,List.not_mem_nil,false_implies,
    implies_true,and_true]
  exact ⟨h,by rw [a] at m ⊢; exact m,by rw [b] at n ⊢; exact n⟩

variable {tag s p R T v} (hs : Budget tag q s R) (hp : Budget tag q p T)
include hs hp

theorem charged (v u : V) (b : Bool) (x : Input t) : (used R T v u b x).card ≤ 3*q := by
  have own := (card_union_le _ _).trans (Nat.add_le_add (hs v x).1 (hp v x).1)
  have extra : (if b then R u x else T u x).card ≤ q := by
    split
    · exact (hs u x).1
    exact (hp u x).1
  exact (card_union_le _ _).trans ((Nat.add_le_add own extra).trans (by omega))

theorem replay (v u : V) (b : Bool) (S : Group t) (c : Record V t)
    (x y : Input t) (same : Same (tag v) (names tag v c) x y) (rows : ∀ i ∈ S, x.2 i = y.2 i)
    (nz : signed tag s p R T v c (u,b,S) x ≠ 0) :
    signed tag s p R T v c (u,b,S) y = signed tag s p R T v c (u,b,S) x := by
  have pass : record tag s p v x = c ∧ used R T v u b x = S := by
    by_contra h
    simp [signed,h] at nz
  obtain ⟨rfl,rfl⟩ := pass
  obtain ⟨r,e⟩ := (hs v x).2 y same.1
    (fun i hi => rows i (mem_union_left _ (mem_union_left _ hi)))
  obtain ⟨t',f⟩ := (hp v x).2 y same.1
    (fun i hi => rows i (mem_union_left _ (mem_union_right _ hi)))
  have agree : record tag s p v y = record tag s p v x := by
    have h := same.2
    simp [names,record] at h
    simp [record,key,e,f,same.1,h.1,h.2]
  cases b
  · have chosen : s v x = some u := by
      by_contra no
      simp [signed,incidence,edge,no] at nz
    obtain ⟨a,g⟩ := (hp u x).2 y
      (same.2 _ (by simp [names,record,chosen]))
      (fun i hi => rows i (mem_union_right _ (by simpa only [Bool.false_eq_true,if_false] using hi)))
    simp [signed,agree,used,r,t',a,incidence,edge,e,g]
  · have chosen : p v x = some u := by
      by_contra no
      simp [signed,incidence,edge,no] at nz
    obtain ⟨a,g⟩ := (hs u x).2 y
      (same.2 _ (by simp [names,record,chosen]))
      (fun i hi => rows i (mem_union_right _ (by simpa only [if_true] using hi)))
    simp [signed,agree,used,r,t',a,incidence,edge,f,g]

theorem observe (v : V) (c : Record V t) (l : Index V t) :
    ∃ S : Group t, S.card ≤ 3*q ∧ Sees (tag v) (names tag v c) S (signed tag s p R T v c l) := by
  obtain ⟨u,b,S⟩ := l
  by_cases e : S.card ≤ 3*q
  · refine ⟨S,e,?_⟩
    intro x y h m r
    by_cases a : signed tag s p R T v c (u,b,S) x ≠ 0
    · exact (replay hs hp v u b S c x y ⟨h,m⟩ r a).symm
    by_cases f : signed tag s p R T v c (u,b,S) y ≠ 0
    · exact replay hs hp v u b S c y x ⟨h.symm,fun z hz => (m z hz).symm⟩
        (fun i hi => (r i hi).symm) f
    exact (not_ne_iff.mp a).trans (not_ne_iff.mp f).symm
  refine ⟨∅,by simp,?_⟩
  have no (x : Input t) : used R T v u b x ≠ S := fun h => e (h ▸ charged hs hp v u b x)
  intro x y _ _ _
  simp [signed,no]

omit hs hp
variable [Fintype V]

def groupedFlow (tag : V → Tag t) (s p : Pointer V t) (v : V) (c : Record V t) (x : Input t) :=
  if record tag s p v x = c then flow s p x v else 0

theorem expand (tag : V → Tag t) (s p : Pointer V t) (R T : Log V t)
    (v : V) (c : Record V t) (x : Input t) :
    groupedFlow tag s p v c x = ∑ l, signed tag s p R T v c l x := by
  simp only [Fintype.sum_prod_type]
  by_cases e : record tag s p v x = c <;> simp [groupedFlow,e,signed,flow]

#print axioms Joint.observe
#print axioms Joint.expand
end
end Joint
