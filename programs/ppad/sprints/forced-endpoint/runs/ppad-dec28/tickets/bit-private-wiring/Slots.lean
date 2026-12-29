import Std

/- Each logical coordinate has a pair of payload bits. The four masks are
   wire values at the specified source and target controls. -/
namespace PrivateWiring
abbrev Slot := Bool × Bool
abbrev Payload (I : Type) := I → Slot
abbrev Mask (I : Type) := I → Bool
variable {I : Type}

def move (a d : Bool) (s : Slot) : Slot := (d && s.2, a && !s.1)

theorem slot (a d b f : Bool) (s t : Slot) :
    (move a d s = t ∧ move f b t = s) ↔
    ((a && b) = false ∧ (d && f) = false ∧ s = (false, f) ∧ t = (false, a)) := by
  rcases s with ⟨i,j⟩
  rcases t with ⟨k,l⟩
  revert a d b f i j k l
  decide +kernel

def pack (a : Mask I) : Payload I := fun i => (false, a i)
def edge (a d b f : Mask I) (s t : Payload I) : Prop :=
  (fun i => move (a i) (d i) (s i)) = t ∧ (fun i => move (f i) (b i) (t i)) = s

theorem payload (a d b f : Mask I) (s t : Payload I) :
    edge a d b f s t ↔
    (∀ i, (a i && b i) = false) ∧ (∀ i, (d i && f i) = false) ∧ s = pack f ∧ t = pack a := by
  constructor
  · rintro ⟨hs, ht⟩
    have law (i : I) := (slot (a i) (d i) (b i) (f i) (s i) (t i)).mp
      ⟨congrFun hs i, congrFun ht i⟩
    exact ⟨fun i => (law i).1, fun i => (law i).2.1, funext fun i => (law i).2.2.1,
      funext fun i => (law i).2.2.2⟩
  · rintro ⟨h₁, h₂, rfl, rfl⟩
    have law (i : I) := (slot (a i) (d i) (b i) (f i) (pack f i) (pack a i)).mpr
      ⟨h₁ i, h₂ i, rfl, rfl⟩
    exact ⟨funext fun i => (law i).1, funext fun i => (law i).2⟩

def lit (x : I → Bool) : Mask (I × Bool) := fun k => decide (x k.1 = k.2)
def opp (x : I → Bool) : Mask (I × Bool) := fun k => !lit x k
def off : Mask I := fun _ => false

theorem agree (x y : I → Bool) :
    (∀ k, (lit x k && opp y k) = false) ↔ x = y := by
  constructor
  · intro h
    funext i
    have e := h (i, x i)
    simp [opp, lit] at e
    exact e.symm
  · rintro rfl k
    simp [opp]

theorem outward (x y : I → Bool) (s t : Payload (I × Bool)) :
    edge (lit x) off (opp y) off s t ↔
    x = y ∧ s = pack off ∧ t = pack (lit x) := by
  rw [payload, agree]
  simp [off]

theorem returning (x y : I → Bool) (s t : Payload (I × Bool)) :
    edge off (opp x) off (lit y) s t ↔
    x = y ∧ s = pack (lit x) ∧ t = pack off := by
  rw [payload]
  have same : (∀ i, (opp x i && lit y i) = false) ↔ x = y := by
    simp only [Bool.and_comm (opp x _) _]
    exact (agree y x).trans eq_comm
  rw [same]
  simp [off]
  rintro rfl _
  rfl

#print axioms slot
#print axioms payload
#print axioms agree
#print axioms outward
#print axioms returning
end PrivateWiring
