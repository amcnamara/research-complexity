import Mass

/-! Subcubes in actual images of rectangles. A branch fixing no head bit
must work with each of the two specified output bits at every tail. -/
namespace Masks
open Finset
variable {n : ℕ}
abbrev Face := Word (Option Bool)

def entry (x : Bool) (y : Table) := if y.1 then y.2 else (x != y.2)

def decode (x : Row n) (y : Col n) : Row n := fun i => entry (x i) (y i)

def pins (C : Face n) := ∑ i, (if (C i).isSome then 1 else 0 : ℕ)

def allows (j : Option Bool) (b : Bool) := ∀ v, j = some v → b = v

def Fits (C : Face n) (z : Row n) := ∀ i, allows (C i) (z i)

def Contains (A : Set (Row n)) (B : Set (Col n)) (C : Face n) :=
  ∀ z, Fits C z → ∃ x ∈ A, ∃ y ∈ B, decode x y = z

variable {A : Set (Row (n+1))} {B : Set (Col (n+1))}
  {X : Set (Row n)} {Y : Set (Col n)} {j : Option Bool}

def Extends (A : Set (Row (n+1))) (B : Set (Col (n+1)))
    (X : Set (Row n)) (Y : Set (Col n)) (j : Option Bool) :=
  ∀ x ∈ X, ∀ y ∈ Y, ∀ b, allows j b →
    ∃ u, pre u x ∈ A ∧ ∃ v, pre v y ∈ B ∧ entry u v = b

lemma extendFace (e : Extends A B X Y j) {C : Face n} (h : Contains X Y C) :
    Contains A B (pre j C) := by
  intro z fits
  have tail : Fits C (fun i => z i.succ) := fun i => by
    simpa only [preS] using fits i.succ
  obtain ⟨x,hx,y,hy,eq⟩ := h _ tail
  obtain ⟨u,hu,v,hv,head⟩ := e x hx y hy (z 0) (by simpa using fits 0)
  refine ⟨_,hu,_,hv,?_⟩
  funext i
  cases i using Fin.cases with
  | zero => simpa [decode] using head
  | succ i => simpa [decode] using congrFun eq i

lemma pinPre (C : Face n) (j : Option Bool) :
    pins (pre j C) = (if j.isSome then 1 else 0) + pins C := by
  simp only [pins, Fin.sum_univ_succ, pre0, preS]

lemma fixC (A : Set (Row (n+1))) (B : Set (Col (n+1))) (b : Bool) :
    Extends A B (sec A false ∪ sec A true) (sec B (true,b)) (some b) := by
  intro x hx y hy t ht
  have e := (ht b rfl).symm
  rcases hx with hx|hx
  · exact ⟨false,hx,(true,b),hy,e⟩
  · exact ⟨true,hx,(true,b),hy,e⟩

lemma fixM (A : Set (Row (n+1))) (B : Set (Col (n+1))) (u v : Bool) :
    Extends A B (sec A u) (sec B (false,v)) (some (u != v)) := by
  intro x hx y hy t ht
  exact ⟨u,hx,(false,v),hy,(ht _ rfl).symm⟩

lemma freeA (A : Set (Row (n+1))) (B : Set (Col (n+1))) :
    Extends A B (sec A false ∩ sec A true)
      (sec B (false,false) ∪ sec B (false,true)) none := by
  intro x hx y hy t _
  rcases hy with hy|hy
  · refine ⟨t,?_,(false,false),hy,?_⟩
    · cases t
      · exact hx.1
      · exact hx.2
    · cases t <;> rfl
  · refine ⟨!t,?_,(false,true),hy,?_⟩
    · cases t
      · exact hx.2
      · exact hx.1
    · cases t <;> rfl

lemma freeB (A : Set (Row (n+1))) (B : Set (Col (n+1))) :
    Extends A B (sec A false ∪ sec A true)
      (sec B (false,false) ∩ sec B (false,true)) none := by
  intro x hx y hy t _
  rcases hx with hx|hx
  · refine ⟨false,hx,(false,t),?_,?_⟩
    · cases t
      · exact hy.1
      · exact hy.2
    · cases t <;> rfl
  · refine ⟨true,hx,(false,!t),?_,?_⟩
    · cases t
      · exact hy.2
      · exact hy.1
    · cases t <;> rfl

end Masks
