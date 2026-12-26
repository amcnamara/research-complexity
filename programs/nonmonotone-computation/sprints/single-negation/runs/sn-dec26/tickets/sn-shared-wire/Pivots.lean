import Std

/-! The order reversal test for a single Boolean output.
    Prop represents one bit. Only the semantics are formalized. -/
namespace Pivots

variable {I : Type}
abbrev Word (I : Type) := I → Prop
abbrev Bit (I : Type) := Word I → Prop

def sub (x y : Word I) : Prop := ∀ i, x i → y i
def mono (a : Bit I) : Prop := ∀ ⦃x y⦄, sub x y → a x → a y
def add (x : Word I) (i : I) : Word I := fun j => x j ∨ j = i
def erase (x : Word I) (i : I) : Word I := fun j => x j ∧ j ≠ i
def comp (x : Word I) : Word I := fun i => ¬x i
def pivot (a d : Bit I) : Bit I := fun x => ¬a x ∧ d x
def low (w : Bit I) (p : Word I) :=
  w p ∧ ∀ z, w z → sub z p → sub p z
def high (w : Bit I) (q : Word I) :=
  w q ∧ ∀ z, w z → sub q z → sub z q

theorem refl (x : Word I) : sub x x := fun _ h => h
theorem trans {x y z : Word I} (xy : sub x y) (yz : sub y z) : sub x z :=
  fun i a => yz i (xy i a)

-- Minimize only the coordinates in a finite list.
theorem shrink (w : Bit I) (l : List I) (x : Word I) (wx : w x) :
    ∃ p, w p ∧ sub p x ∧ ∀ z, w z → sub z p → ∀ i ∈ l, p i → z i := by
  classical
  induction l generalizing x with
  | nil => exact ⟨x, wx, refl x, by simp⟩
  | cons i l ih =>
    by_cases ex : ∃ y, w y ∧ sub y x ∧ ¬ y i
    · obtain ⟨y, wy, yx, yi⟩ := ex
      obtain ⟨p, wp, py, rest⟩ := ih y wy
      refine ⟨p, wp, trans py yx, ?_⟩
      intro z wz zp j mem pj
      rcases List.mem_cons.mp mem with h | h
      · subst j
        exact (yi (py i pj)).elim
      · exact rest z wz zp j h pj
    · obtain ⟨p, wp, px, rest⟩ := ih x wx
      refine ⟨p, wp, px, ?_⟩
      intro z wz zp j mem pj
      rcases List.mem_cons.mp mem with h | h
      · subst j
        exact Classical.byContradiction fun zi => ex ⟨z, wz, trans zp px, zi⟩
      · exact rest z wz zp j h pj

theorem endpoints (l : List I) (all : ∀ i, i ∈ l) (w : Bit I)
    (x : Word I) (wx : w x) :
    (∃ p, low w p ∧ sub p x) ∧ (∃ q, high w q ∧ sub x q) := by
  classical
  obtain ⟨p, wp, px, minimal⟩ := shrink w l x wx
  refine ⟨⟨p, ⟨wp, fun z wz zp i => minimal z wz zp i (all i)⟩, px⟩, ?_⟩
  have twice (y : Word I) : comp (comp y) = y := by funext i; simp [comp]
  have flip {y z : Word I} (h : sub y z) : sub (comp z) (comp y) :=
    fun i f g => f (h i g)
  obtain ⟨q, wq, qx, minq⟩ := shrink (fun y => w (comp y)) l (comp x) (by
    dsimp; rw [twice]; exact wx)
  refine ⟨comp q, ⟨wq, ?_⟩, by simpa only [twice] using flip qx⟩
  intro z wz qz
  have cz : sub (comp z) q := by simpa only [twice] using flip qz
  have qc : sub q (comp z) :=
    fun i => minq (comp z) (by rw [twice]; exact wz) cz i (all i)
  simpa only [twice] using flip qc

def signal (a d : Bit I) (t : I → Bit I) (x : Word I) : Word I :=
  fun i => a (add x i) ∨ (t i x ∧ d (erase x i))

def image (a d : Bit I) (t : I → Bit I) (x : Word I) := comp (signal a d t x)

theorem reverse (a d : Bit I) (t : I → Bit I) (ma : mono a) (md : mono d)
    (mt : ∀ i, mono (t i)) {x y : Word I} (xy : sub x y) :
    sub (image a d t y) (image a d t x) := by
  intro i yi xi
  apply yi
  rcases xi with hit | ⟨vote, keep⟩
  · exact Or.inl (ma (fun j h => Or.imp (xy j) id h) hit)
  · exact Or.inr ⟨mt i xy vote, md (fun j h => ⟨xy j h.1, h.2⟩) keep⟩

theorem extend (a d : Bit I) (t : I → Bit I) (ma : mono a)
    {p : Word I} (hp : low (pivot a d) p) : sub p (image a d t p) := by
  intro i pi si
  rcases si with hit | ⟨_, keep⟩
  · exact hp.1.1 (ma (fun j h => h.elim id (fun e => e.symm ▸ pi)) hit)
  · have ep : sub (erase p i) p := fun _ h => h.1
    have we : pivot a d (erase p i) := ⟨fun h => hp.1.1 (ma ep h), keep⟩
    exact (hp.2 _ we ep i pi).2 rfl

theorem restrict (a d : Bit I) (t : I → Bit I) (md : mono d)
    {q : Word I} (hq : high (pivot a d) q) : sub (image a d t q) q := by
  intro i ri
  have qa : sub q (add q i) := fun _ h => Or.inl h
  have wa : pivot a d (add q i) := ⟨fun h => ri (.inl h), md qa hq.1.2⟩
  exact hq.2 _ wa qa i (.inr rfl)

def plug (a d z : Bit I) : Bit I := fun x => a x ∨ (d x ∧ z x)
def output (a d g : Bit I) := plug a d (comp g)
def dual (g : Bit I) : Bit I := fun v => ¬ g (comp v)

theorem constantOn (a d g : Bit I) (mg : mono g) (mf : mono (output a d g))
    {x y : Word I} (wx : pivot a d x) (wy : pivot a d y) (xy : sub x y) :
    g x ↔ g y := by
  refine ⟨mg xy, fun gy => Classical.byContradiction fun nx => ?_⟩
  rcases mf xy (Or.inr ⟨wx.2, nx⟩) with ha | h
  · exact wy.1 ha
  · exact h.2 gy

def closed (a d : Bit I) (t : I → Bit I) :=
  ∀ x, pivot a d x → pivot a d (image a d t x)
def works (a d : Bit I) (t : I → Bit I) (g : Bit I) :=
  ∀ x, plug a d (fun y => dual g (signal a d t y)) x ↔ output a d g x

theorem agrees (l : List I) (all : ∀ i, i ∈ l) (a d : Bit I) (t : I → Bit I)
    (ma : mono a) (md : mono d) (mt : ∀ i, mono (t i)) (cl : closed a d t)
    (g : Bit I) (mg : mono g) (mf : mono (output a d g))
    (x : Word I) (wx : pivot a d x) : g x ↔ g (image a d t x) := by
  obtain ⟨p, hp, px⟩ := (endpoints l all _ x wx).1
  have first := constantOn a d g mg mf hp.1 wx px
  have mid := constantOn a d g mg mf hp.1 (cl p hp.1) (extend a d t ma hp)
  have last := constantOn a d g mg mf (cl x wx) (cl p hp.1) (reverse a d t ma md mt px)
  exact first.symm.trans (mid.trans last.symm)

-- A fixed vector works for every compatible guard exactly under closure.
theorem universal (l : List I) (all : ∀ i, i ∈ l) (a d : Bit I) (t : I → Bit I)
    (ma : mono a) (md : mono d) (mt : ∀ i, mono (t i)) (ad : ∀ x, a x → d x) :
    closed a d t ↔ ∀ g, mono g → mono (output a d g) → works a d t g := by
  classical
  constructor
  · intro cl g mg mf x
    by_cases ax : a x
    · simp [plug, output, ax]
    by_cases dx : d x
    · have eq := agrees l all a d t ma md mt cl g mg mf x ⟨ax, dx⟩
      change (a x ∨ (d x ∧ ¬g (image a d t x))) ↔ a x ∨ (d x ∧ ¬g x)
      rw [eq]
    · simp [plug, output, ax, dx]
  · intro ok x wx
    have sameA : output a d a = d := by
      funext y
      change (a y ∨ (d y ∧ ¬a y)) = d y
      apply propext
      exact ⟨fun h => h.elim (ad y) And.left, fun dy =>
        (Classical.em (a y)).elim Or.inl (fun no => Or.inr ⟨dy, no⟩)⟩
    have sameD : output a d d = a := by
      funext y
      change (a y ∨ (d y ∧ ¬d y)) = a y
      simp
    have left := (ok a ma (by rw [sameA]; exact md) x).mpr (Or.inr ⟨wx.2, wx.1⟩)
    have right := ok d md (by rw [sameD]; exact ma) x
    constructor
    · exact left.elim (fun h => (wx.1 h).elim) (fun h => h.2)
    · apply Classical.byContradiction
      intro missing
      rcases right.mp (Or.inr ⟨wx.2, missing⟩) with h | h
      · exact wx.1 h
      · exact h.2 wx.2

-- Fixed anchor b. The sign of the tie is opposite the preferred bit.
def maj (x y b : Word I) : Word I :=
  fun i => (x i ∧ y i) ∨ (x i ∧ b i) ∨ (y i ∧ b i)

def ties (b : Word I) (i : I) : Bit I := fun _ => ¬b i

theorem oneStep (a d : Bit I) (ma : mono a) (md : mono d)
    {x : Word I} (wx : pivot a d x) (b : Word I) (i : I) :
    ∃ y, pivot a d y ∧ (y i ↔ image a d (ties b) x i) ∧
      (∀ j, j ≠ i → (y j ↔ x j)) ∧ ((x i ↔ b i) → (y i ↔ x i)) := by
  classical
  have plus : sub x (add x i) := fun _ h => Or.inl h
  have minus : sub (erase x i) x := fun _ h => h.1
  have present : x i → ¬a (add x i) := fun xi on =>
    wx.1 (ma (fun j h => h.elim id fun e => e.symm ▸ xi) on)
  have absent : ¬x i → d (erase x i) := fun no =>
    md (fun j h => ⟨h, fun e => no (e ▸ h)⟩) wx.2
  by_cases bi : b i
  · by_cases hit : a (add x i)
    · have off : ¬x i := fun xi => present xi hit
      exact ⟨x, wx, by simp [image, comp, signal, hit, off], fun _ _ => Iff.rfl,
        fun _ => Iff.rfl⟩
    · refine ⟨add x i, ⟨hit, md plus wx.2⟩, ?_, ?_, ?_⟩
      · simp [image, comp, signal, ties, hit, bi, add]
      · intro j ne; simp [add, ne]
      · intro same; simp [add, same.mpr bi]
  · by_cases keep : d (erase x i)
    · refine ⟨erase x i, ⟨fun h => wx.1 (ma minus h), keep⟩, ?_, ?_, ?_⟩
      · simp [image, comp, signal, ties, bi, keep, erase]
      · intro j ne; simp [erase, ne]
      · intro same; simp [erase, same, bi]
    · have on := Classical.byContradiction (fun off => keep (absent off))
      exact ⟨x, wx, by simp [image, comp, signal, on, present on, keep],
        fun _ _ => Iff.rfl, fun _ => Iff.rfl⟩

private theorem chooseBit (x y b : Prop) (agree : (x ↔ b) → (y ↔ x)) :
    ((y ∧ x) ∨ (y ∧ b) ∨ (x ∧ b)) ↔ y := by
  classical
  by_cases hx : x
  · by_cases hb : b
    · have hy := (agree (iff_of_true hx hb)).mpr hx
      simp [hx, hb, hy]
    · simp [hx, hb]
  · by_cases hb : b
    · simp [hx, hb]
    · have hy : ¬y := fun yes => hx ((agree (iff_of_false hx hb)).mp yes)
      simp [hx, hb, hy]

theorem majority (l : List I) (all : ∀ i, i ∈ l) (a d : Bit I)
    (ma : mono a) (md : mono d) (b : Word I)
    (merge : ∀ x y, pivot a d x → pivot a d y → pivot a d (maj x y b)) :
    closed a d (ties b) := by
  classical
  intro x wx
  let r := image a d (ties b) x
  have build (s : List I) : ∃ y, pivot a d y ∧
      (∀ j ∈ s, y j ↔ r j) ∧ (∀ j, j ∉ s → (y j ↔ x j)) := by
    induction s with
    | nil => exact ⟨x, wx, by simp, fun _ _ => Iff.rfl⟩
    | cons i tail ih =>
      obtain ⟨y, wy, inc, exc⟩ := ih
      by_cases done : i ∈ tail
      · refine ⟨y, wy, ?_, ?_⟩
        · intro j jmem
          rcases List.mem_cons.mp jmem with h | h
          · subst j; exact inc _ done
          · exact inc _ h
        · exact fun j no => exc _ (fun h => no (List.mem_cons_of_mem _ h))
      obtain ⟨z, wz, zi, other, same⟩ := oneStep a d ma md wx b i
      have keep (j : I) (ne : j ≠ i) : maj y z b j ↔ y j := by
        have eq := (oneStep a d ma md wx b j).choose_spec
        have agree : (x j ↔ b j) → (y j ↔ x j) := by
          intro h
          by_cases inside : j ∈ tail
          · exact (inc _ inside).trans (eq.2.1.symm.trans (eq.2.2.2 h))
          · exact exc _ inside
        unfold maj
        rw [other j ne]
        exact chooseBit _ _ _ agree
      refine ⟨maj y z b, merge y z wy wz, ?_, ?_⟩
      · intro j mem
        rcases List.mem_cons.mp mem with h | h
        · subst j
          change maj y z b i ↔ image a d (ties b) x i
          rw [← zi]
          unfold maj
          rw [exc _ done]
          rw [@and_comm (x i) (z i), @or_comm (x i ∧ b i) (z i ∧ b i)]
          exact chooseBit _ _ _ same
        · exact (keep j (fun e => done (e ▸ h))).trans (inc _ h)
      · intro j no
        simp only [List.mem_cons, not_or] at no
        exact (keep j no.1).trans (exc _ no.2)
  obtain ⟨y, wy, eq, _⟩ := build l
  have yr : y = r := funext fun i => propext (eq i (all i))
  change pivot a d r
  rw [← yr]
  exact wy

#print axioms oneStep
#print axioms majority
#print axioms endpoints
#print axioms reverse
#print axioms extend
#print axioms restrict
#print axioms agrees
#print axioms universal

end Pivots
