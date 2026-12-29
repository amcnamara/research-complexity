import Pair
namespace Pair
open Chains
variable {I B Z : Type} (D : Data I B Z)

theorem middle (cy : follow (h D) true) (e : Bool) :
    output D e false = input D true e := by
  have c := (cy (fun _ => true)).mpr ⟨true,fun _ => rfl,rfl⟩
  have cp : (fun i => bit true (h D i)) = fun _ => true := funext fun i => (c i).symm
  have off (j : Option I) : bit false j = false := by cases j <;> rfl
  simp [input, output, cp, off]

theorem threeBlue (ok : Layout D) (cy : follow (h D) true) (v : V I B Z) :
    endpt D v ↔ v = input D false true ∨ v = output D false true ∨ v = output D true true := by
  have ti (e f) : out D (input D e f) := (tail D ok true cy _).mpr ⟨e,f,fun _ => rfl,rfl⟩
  have ho (e f) : into D (output D e f) := (head D ok true cy _).mpr ⟨e,f,fun _ => rfl,rfl⟩
  have sinks (e) : endpt D (output D e true) := by
    have nz : output D e true ≠ zero := by
      intro eq
      have bad : true = false := congrArg (fun x => x.p D.o) eq
      contradiction
    refine ⟨nz, Or.inr ⟨ho e true, ?_⟩⟩
    intro t
    obtain ⟨a,b,_,eq⟩ := (tail D ok true cy _).mp t
    have bad := congrArg (fun x => x.t (D.pos D.o)) eq
    simp [output,input,ok.index,bit] at bad
  constructor
  · rintro ⟨nz, ⟨t,nh⟩|⟨i,nt⟩⟩
    · obtain ⟨e,f,_,rfl⟩ := (tail D ok true cy _).mp t
      cases e with
      | false =>
        cases f with
        | false => exact False.elim (nz (origin D))
        | true => exact Or.inl rfl
      | true =>
        have k := ho f false
        rw [middle D cy] at k
        exact False.elim (nh k)
    · obtain ⟨e,f,_,rfl⟩ := (head D ok true cy _).mp i
      cases f with
      | false =>
        rw [middle D cy] at nt
        exact False.elim (nt (ti _ _))
      | true =>
        right
        cases e <;> simp
  · rintro (rfl|rfl|rfl)
    · refine ⟨fun eq => Bool.noConfusion (congrArg V.q eq), Or.inl ⟨ti _ _, ?_⟩⟩
      intro hd
      obtain ⟨e,f,_,eq⟩ := (head D ok true cy _).mp hd
      have bad := congrArg (fun v => v.p D.o) eq
      simp [input,output] at bad
      cases hz : h D D.o <;> simp [hz,bit] at bad
    · exact sinks false
    · exact sinks true

theorem threeRed (ok : Layout D) (cy : follow (h D) false) (i : I) (gone : h D i = none)
    (v : V I B Z) :
    endpt D v ↔ v = input D true false ∨ v = output D false false ∨ v = output D true false := by
  have ti (e) : out D (input D e false) := (tail D ok false cy _).mpr ⟨e,false,fun h => h,rfl⟩
  have ho (e) : into D (output D e false) := (head D ok false cy _).mpr ⟨e,false,fun h => h,rfl⟩
  have apart (e f g k) : input D e f ≠ output D g k := by
    intro eq
    have bad := congrArg (fun v => v.p i) eq
    simp [input,output,gone,bit] at bad
  have sinks (e) : endpt D (output D e false) := by
    refine ⟨fun eq => Bool.noConfusion (congrArg V.c eq), Or.inr ⟨ho _,?_⟩⟩
    intro t
    obtain ⟨a,b,_,eq⟩ := (tail D ok false cy _).mp t
    exact apart a b _ _ eq.symm
  constructor
  · rintro ⟨nz, ⟨t,_⟩|⟨i',_⟩⟩
    · obtain ⟨e,f,on,rfl⟩ := (tail D ok false cy _).mp t
      have q := Bool.eq_false_iff.mpr (fun h => Bool.noConfusion (on h))
      subst f
      cases e with
      | false => exact False.elim (nz (origin D))
      | true => exact Or.inl rfl
    · obtain ⟨e,f,on,rfl⟩ := (head D ok false cy _).mp i'
      have q := Bool.eq_false_iff.mpr (fun h => Bool.noConfusion (on h))
      subst f
      right
      cases e <;> simp
  · rintro (rfl|rfl|rfl)
    · refine ⟨fun eq => Bool.noConfusion (congrArg V.c eq), Or.inl ⟨ti _, ?_⟩⟩
      intro hd
      obtain ⟨e,f,_,eq⟩ := (head D ok false cy _).mp hd
      exact apart _ _ _ _ eq
    · exact sinks false
    · exact sinks true

def triple (f : Bool) := [input D (!f) f, output D false f, output D true f]

theorem distinct (f : Bool) (i : I) (cut : f = false → h D i = none) :
    (triple D f).Nodup ∧ ∀ v ∈ triple D f, v.c = !f := by
  have bad (e) : input D (!f) f ≠ output D e f := by
    intro eq
    have b := congrArg (fun v => v.p i) eq
    cases f with
    | false => simp [input,output,cut rfl,bit] at b
    | true => cases hz : h D i <;> simp [input,output,hz,bit] at b
  have sep : output D false f ≠ output D true f :=
    fun eq => Bool.noConfusion (congrArg V.q eq)
  constructor
  · simp [triple,bad,sep]
  · intro v hv
    simp only [triple,List.mem_cons,List.not_mem_nil,or_false] at hv
    rcases hv with rfl|rfl|rfl <;> rfl

#print axioms middle
#print axioms threeBlue
#print axioms threeRed
#print axioms distinct
end Pair
