import Std

/- Mutual edges in the two synthetic controls. We use Prop for each bit.
   Indexing starts at one, with unused cells zero in canonical states. -/
namespace Optional

namespace Pairs
variable {Z : Type}
structure Vertex (Z : Type) where
  colour : Prop
  tag : Prop
  phase : Prop
  data : Z

def succ (b d : Prop) (F : Z → Z) (v : Vertex Z) : Vertex Z :=
  ⟨ifBit (d ∧ v.tag) (¬b) b, v.tag, True, F v.data⟩
where ifBit (p x y : Prop) := (p ∧ x) ∨ (¬p ∧ y)

noncomputable def pred (b : Prop) (zero : Z) (v : Vertex Z) : Vertex Z := by
  classical
  exact ⟨b ∧ v.tag, v.tag, False, if v.tag then v.data else zero⟩

theorem allEdges (b d : Prop) (F : Z → Z) (zero : Z) (v : Vertex Z) :
    pred b zero (succ b d F v) = v ↔
    v = ⟨False, False, False, zero⟩ ∨
    (v = ⟨b, True, False, v.data⟩ ∧ F v.data = v.data) := by
  obtain ⟨c, t, r, z⟩ := v
  by_cases ht : t <;> simp [succ, pred, ht, eq_comm, and_assoc]

theorem gateCheck (a : Prop) (q : Prop) : ((¬a ∧ ¬q) ↔ q) ↔ (a ∧ ¬q) := by
  by_cases ha : a <;> by_cases hq : q <;> simp [ha, hq]

end Pairs
end Optional

namespace Optional.Path

abbrev Word := Nat → Prop

structure Circuit where
  g : Nat
  pos : 0 < g
  gate : Nat → Word → Prop
  val : Word
  stable : ∀ i, 0 < i → i ≤ g → ∀ z : Word,
    (∀ j, 0 < j → j < i → (z j ↔ val j)) → (gate i z ↔ val i)

structure Vertex where
  colour : Prop
  clock : Word
  data : Word

def ticks (t : Nat) : Word := fun i => 0 < i ∧ i ≤ t
def start (u : Word) (i : Nat) := i = 1 ∨ u (i - 1)
def up (g : Nat) (u : Word) : Word :=
  fun i => 0 < i ∧ i ≤ g + 3 ∧ start u i
def down (g : Nat) (d : Prop) (u : Word) : Word :=
  fun i => 0 < i ∧ i < g + 3 ∧ u i ∧ u (i+1) ∧ (d → i = g+1 → u (g+3))

theorem clockPrefix (g : Nat) (d : Prop) (u : Word)
    (h : down g d (up g u) = u) :
    ∃ t, t < g+3 ∧ u = ticks t ∧ ¬(d ∧ t = g+1) := by
  have step (i : Nat) (hi : u i) : 0 < i ∧ i < g+3 ∧ start u i := by
    rw [← h] at hi
    exact ⟨hi.1, hi.2.1, hi.2.2.1.2.2⟩
  have aux (k : Nat) : ∃ t ≤ k, ∀ i ≤ k, u i ↔ ticks t i := by
    induction k with
    | zero =>
      refine ⟨0, (Nat.le_refl _), ?_⟩
      intro i hi
      exact ⟨fun hu => False.elim ((Nat.not_lt_of_ge hi) (step i hu).1),
        fun hh => False.elim ((Nat.not_lt_of_ge hi) hh.1)⟩
    | succ k ih =>
      obtain ⟨t, ht, hh⟩ := ih
      by_cases he : u (k+1)
      · have htk : t = k := by
          rcases (step _ he).2.2 with ho | hp
          · omega
          · have hle := ((hh k (Nat.le_refl _)).mp hp).2
            omega
        subst t
        refine ⟨k+1, (Nat.le_refl _), ?_⟩
        intro i hi
        by_cases hit : i = k+1
        · subst i
          simp [he, ticks]
        · rw [hh i (by omega)]
          unfold ticks
          omega
      · refine ⟨t, by omega, ?_⟩
        intro i hi
        by_cases hit : i = k+1
        · subst i
          simp [he, ticks, Nat.lt_succ_of_le ht]
        · exact hh i (by omega)
  obtain ⟨t, ht, hh⟩ := aux (g+2)
  have hu : u = ticks t := by
    funext i
    apply propext
    by_cases hi : i ≤ g+2
    · exact hh i hi
    · exact ⟨fun h' => by have := (step _ h').2.1; omega,
        fun h' => by have := h'.2; omega⟩
  refine ⟨t, by omega, hu, ?_⟩
  rintro ⟨hd, rfl⟩
  have high : u (g+1) := by rw [hu]; simp [ticks]
  rw [← h] at high
  have bad := (high.2.2.2.2 hd rfl).2.2
  simp [start, hu, ticks] at bad

variable (C : Circuit) (b d : Prop)

def partialData (t : Nat) : Word := fun i => 0 < i ∧ i ≤ C.g ∧ i ≤ t ∧ C.val i

def node (t : Nat) : Vertex :=
  ⟨(t = C.g+1 ∧ C.val C.g) ∨ (t = C.g+3 ∧ b), ticks t, partialData C t⟩

def write (u z : Word) : Word :=
  fun i => 0 < i ∧ i ≤ C.g ∧ start u i ∧ C.gate i z

def erase (u z : Word) : Word := fun i => u (i+1) ∧ z i

def succ (v : Vertex) : Vertex :=
  ⟨(v.clock (C.g+2) ∧ b) ∨ (¬v.clock (C.g+1) ∧ v.data C.g),
    up C.g v.clock, write C v.clock v.data⟩

def pred (v : Vertex) : Vertex :=
  ⟨v.clock (C.g+2) ∧ ¬v.clock (C.g+3) ∧ v.data C.g,
    down C.g d v.clock, erase v.clock v.data⟩

theorem upTicks {t : Nat} (ht : t < C.g+3) : up C.g (ticks t) = ticks (t+1) := by
  funext i
  apply propext
  unfold up ticks start
  simp only [ticks]
  omega

theorem dataForced {t : Nat} (ht : t < C.g+3) (z : Word)
    (hz : erase (up C.g (ticks t)) (write C (ticks t) z) = z) :
    z = partialData C t := by
  rw [upTicks C ht] at hz
  funext i
  apply propext
  induction i using Nat.strongRecOn with
  | ind i ih =>
    have eq := congrFun hz i
    rw [← eq]
    by_cases hi : 0 < i ∧ i ≤ C.g ∧ i ≤ t
    · have hgate := C.stable i hi.1 hi.2.1 z (by
        intro j hj hj'
        rw [ih j hj']
        simp [partialData, hj, show j ≤ C.g by omega, show j ≤ t by omega])
      simp only [erase, ticks, write, start, partialData, hgate]
      by_cases hv : C.val i <;> simp [hv] <;> omega
    · simp only [erase, ticks, write, start, partialData]
      omega

theorem writeNext {t : Nat} :
    write C (ticks t) (partialData C t) = partialData C (t+1) := by
  funext i
  apply propext
  by_cases hi : 0 < i ∧ i ≤ C.g ∧ i ≤ t+1
  · have hgate := C.stable i hi.1 hi.2.1 (partialData C t) (by
      intro j hj hj'
      simp [partialData, hj, show j ≤ C.g by omega, show j ≤ t by omega])
    have hs : start (ticks t) i := by unfold start ticks; omega
    simp [write, hs, hgate, partialData, hi.2.2]
  · simp only [write, start, ticks, partialData]
    omega

theorem succNext {t : Nat} (ht : t < C.g+3) :
    succ C b (node C b t) = node C b (t+1) := by
  simp only [succ, node, upTicks C ht, writeNext, Vertex.mk.injEq, and_true]
  apply propext
  have hp := C.pos
  by_cases hb : b <;> by_cases hv : C.val C.g <;>
    simp [hb, hv, ticks, partialData] <;> omega

theorem predPrev {t : Nat} (ht : t < C.g+3) (hd : ¬(d ∧ t = C.g+1)) :
    pred C d (node C b (t+1)) = node C b t := by
  simp only [pred, node, Vertex.mk.injEq]
  refine ⟨?_, ?_, ?_⟩
  · apply propext
    have hp := C.pos
    by_cases hb : b <;> by_cases hv : C.val C.g <;>
      simp [hb, hv, ticks, partialData] <;> omega
  · funext i
    apply propext
    by_cases h : d <;> simp [down, ticks, h] at hd ⊢ <;> omega
  · funext i
    apply propext
    by_cases hv : C.val i <;> simp [erase, ticks, partialData, hv] <;> omega

theorem allEdges (v : Vertex) :
    pred C d (succ C b v) = v ↔
    ∃ t, t < C.g+3 ∧ ¬(d ∧ t = C.g+1) ∧ v = node C b t := by
  constructor
  · intro h
    obtain ⟨c, u, z⟩ := v
    obtain ⟨t, ht, hu, hd⟩ := clockPrefix C.g d u (congrArg Vertex.clock h)
    subst u
    have hz := dataForced C ht z (congrArg Vertex.data h)
    subst z
    refine ⟨t, ht, hd, ?_⟩
    have hs : succ C b ⟨c, ticks t, partialData C t⟩ = succ C b (node C b t) := rfl
    rw [hs, succNext C b ht, predPrev C b d ht hd] at h
    exact h.symm
  · rintro ⟨t, ht, hd, rfl⟩
    rw [succNext C b ht, predPrev C b d ht hd]

end Optional.Path

#print axioms Optional.Pairs.allEdges
#print axioms Optional.Pairs.gateCheck
#print axioms Optional.Path.succNext
#print axioms Optional.Path.allEdges

namespace Optional.Path
variable (C : Circuit)

/-- The change to S differs from the b=false control on the all-ones colour
    table entry alone. The new terminal colour is the circuit output. -/
def promote (v : Vertex) : Vertex :=
  { succ C False v with colour :=
    (v.clock (C.g+2) ∧ v.data C.g) ∨ (¬v.clock (C.g+1) ∧ v.data C.g) }

theorem promotedEdges (v : Vertex) :
    pred C False (promote C v) = v ↔
    ∃ t, t < C.g+3 ∧ v = node C (C.val C.g) t := by
  change pred C False (succ C (C.val C.g) v) = v ↔ _
  simp [allEdges]

theorem promotedNext {t : Nat} (ht : t < C.g+3) :
    promote C (node C (C.val C.g) t) = node C (C.val C.g) (t+1) := by
  rw [← succNext C (C.val C.g) ht]
  simp only [promote, succ, node, Vertex.mk.injEq, and_true]
  apply propext
  have hp := C.pos
  by_cases hv : C.val C.g <;> simp [hv, ticks, partialData] <;> omega

end Optional.Path

#print axioms Optional.Path.promotedEdges
#print axioms Optional.Path.promotedNext
