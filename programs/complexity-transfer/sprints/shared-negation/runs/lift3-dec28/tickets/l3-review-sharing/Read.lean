import Box
import Boundary
import Replace

/-!
Two ways to supply a symbol to the same decoder. The permissive state
may have missing senders. Good votes need only give bounds on individual
flags. No independence of the indexed messages is assumed.
-/
namespace SharingCheck
open SharedAmplification Finset

variable {X I A L F : Type} {full : Prop} {r w s g t b : ℕ}

/-- A vote is evaluated on each bit separately. Coverage can differ
    between lists. No guarantee is needed from a minority of maps. -/
def Strict (pool : Finset I) (p : I → Prop) : Prop :=
  ∃ y : Finset I, y ⊆ pool ∧ pool.card < y.card + y.card ∧ ∀ i ∈ y, p i

theorem voted (pool good : Finset I) (x : Bool) (signals : I → Flags)
    (sub : good ⊆ pool) (many : pool.card < good.card + good.card)
    (ok : ∀ i ∈ good, Valid full x (signals i)) :
    Valid full x (fun v => Strict pool (fun i => signals i v)) := by
  classical
  constructor
  · rintro v ⟨y, incl, size, yes⟩
    have large := card_union_add_card_inter good y
    have bound := card_le_card (union_subset sub incl)
    have meet : 0 < (good ∩ y).card := by omega
    obtain ⟨i, hi⟩ := card_pos.mp meet
    obtain ⟨a,b'⟩ := mem_inter.mp hi
    exact (ok i a).1 v (yes i b')
  · exact fun h => ⟨good, sub, many, fun i hi => (ok i hi).2 h⟩

theorem lists (available : L → Prop) (x : Bool) (signals : L → Flags)
    (cover : full → ∃ k, available k)
    (ok : ∀ k, Valid (full ∧ available k) x (signals k)) :
    Valid full x (fun v => ∃ k, signals k v) := by
  constructor
  · rintro v ⟨k, h⟩
    exact (ok k).1 v h
  · intro h
    obtain ⟨k, hk⟩ := cover h
    exact ⟨k, (ok k).2 ⟨h, hk⟩⟩

/-- The matching slot need be present only on a full read. -/
def Gated (present : Prop) (r : Flags) : Flags := fun v => present ∧ r v

theorem slot (present : Prop) (live : full → present)
    (x : Bool) (flags : Flags) (ok : present → Valid full x flags) :
    Valid full x (Gated present flags) :=
  ⟨fun v h => (ok h.1).1 v h.2, fun h => ⟨live h, (ok (live h)).2 h⟩⟩

/-- For the scalar channel, the sender vote may only report eligible
    witnesses and, when full, must report every eligible symbol. -/
theorem point (C : X → Tape F) (permit : X → Prop) (sym : X → Bool)
    (recv sender : Tape F → Tape F) (B : Tape F)
    (dest : band r w recv) (src : band r w sender)
    (rank : t ≤ r+g-1) (slack : g+s ≤ w)
    (inj : ∀ x y, permit x → permit y → agreesThrough (t+s) (C x) (C y) → x = y)
    (x : X) (hx : permit x) (eq : agreesThrough r (recv (C x)) (recv B))
    (reply : Flags)
    (upper : ∀ v, reply v → ∃ y, permit y ∧
      agreesThrough r (sender (C y)) (sender (splice r w B (C x))) ∧
      edge r w (C y) (C x) ∧ sym y = v)
    (lower : full → ∀ y, permit y →
      agreesThrough r (sender (C y)) (sender (splice r w B (C x))) →
      edge r w (C y) (C x) → reply (sym y)) :
    Valid full (sym x) reply := by
  constructor
  · intro v h
    obtain ⟨y, hy, a, e, val⟩ := upper v h
    have same := sameRecord C permit dest src rank slack inj x y hx hy eq a e
    exact same ▸ val
  · intro h
    exact lower h x hx (queryAvailable dest src eq) (fun _ _ _ => rfl)

/-- In the two table channels the terminal conditions are on the receiver's
    address and the sender's symbol. The observations need not coincide. -/
theorem addressed (fiber : X → Prop) (key : X → L) (sym : X → Bool)
    (x : X) (hx : fiber x) (unique : ∀ y, fiber y → key y = key x → y = x)
    (tbl : L → Flags)
    (upper : ∀ k v, tbl k v → ∃ y, fiber y ∧ key y = k ∧ sym y = v)
    (lower : full → ∀ y, fiber y → tbl (key y) (sym y)) :
    Valid full (sym x) (tbl (key x)) := by
  constructor
  · intro v hv
    obtain ⟨y, hy, label, value⟩ := upper _ _ hv
    exact unique y hy label ▸ value
  · exact fun h => lower h x hx

/-- For a fixed good receiver and request, discard both exceptional sets
    simultaneously, admit arbitrary flags there, then read any coordinate. -/
theorem incoming {c : Codec A I} (base : Safe c b) (pos : 0 < b) (h : ℕ)
    (msg : Box A h → Bool) (symbols : Box I h → Flags) (matchSlot : Box I h → Prop)
    (broken paths : Finset (Box I h))
    (few : broken.card < (b^h+1)/2) (fewPaths : paths.card < (b^h+1)/2)
    (live : ∀ i, i ∉ broken → i ∉ paths → full → matchSlot i)
    (bounded : ∀ i, i ∉ broken → i ∉ paths → matchSlot i →
      Valid full ((power c h).send msg i) (symbols i)) :
    ∀ a, Valid full (msg a)
      ((power c h).read (fun i => Gated (matchSlot i) (symbols i)) a) := by
  classical
  refine powerSafe pos base h full msg _ (broken ∪ paths) ?_ ?_
  · exact lt_of_le_of_lt (card_union_le _ _) (splitErrors _ _ _ few fewPaths)
  · intro i hi
    rw [mem_union, not_or] at hi
    exact slot _ (live i hi.1 hi.2) _ _ (bounded i hi.1 hi.2)

#print axioms voted
#print axioms lists
#print axioms slot
#print axioms point
#print axioms addressed
#print axioms incoming
end SharingCheck
