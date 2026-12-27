import Mathlib.Data.Fintype.EquivFin

namespace CutWindow

def step (x y : Int) : Prop :=
  (x = -1 ∧ (y = -1 ∨ y = 0)) ∨ (x = 0 ∧ y = 1) ∨ (x = 1 ∧ y = 1)

/-- No rules are imposed beyond the finite interval. -/
structure Line (N : Nat) (mark : Nat → Prop) (s : Nat → Int) : Prop where
  range : ∀ i, i < N → -1 ≤ s i ∧ s i ≤ 1
  first : ∀ i, i < N → mark i → s i ≤ 0
  last : ∀ i, i+1 < N → mark (i+1) → 0 ≤ s i
  next : ∀ i, i+1 < N → ¬mark (i+1) → step (s i) (s (i+1))

variable {N : Nat} {X Y : Nat → Prop} {s : Nat → Int}

-- The endpoints need not be consecutive marks.
theorem hit (h : Line N X s) {a b : Nat} (ab : a < b) (bn : b < N)
    (xa : X a) (xb : X b) : ∃ i, a ≤ i ∧ i < b ∧ s i = 0 := by
  by_contra no
  have neg : ∀ j, a ≤ j → j < b → s j = -1 := by
    intro j aj
    induction aj with
    | refl =>
      intro _
      have x := h.first a (by omega) xa
      have y := h.range a (by omega)
      have z : s a ≠ 0 := fun e => no ⟨a,by omega,ab,e⟩
      omega
    | @step i ai ih =>
      intro jb
      change a ≤ i at ai
      change s (i+1) = -1
      have e := ih (by omega)
      have uncut : ¬ X (i+1) := by
        intro m
        have := h.last i (by omega) m
        omega
      have ok := h.next i (by omega) uncut
      have z : s (i+1) ≠ 0 := fun e => no ⟨i+1,by omega,jb,e⟩
      unfold step at ok
      omega
  cases b with
  | zero => omega
  | succ i =>
    have p := neg i (by omega) (by omega)
    have q := h.last i bn xb
    omega

theorem once (h : Line N X s) {a b : Nat} (ab : a < b) (bn : b < N)
    (no : ∀ i, a < i → i ≤ b → ¬ X i) (za : s a = 0) : s b = 1 := by
  have pos : ∀ j, a+1 ≤ j → j ≤ b → s j = 1 := by
    intro j aj
    induction aj with
    | refl =>
      intro _
      have ok := h.next a (by omega) (no _ (by omega) (by omega))
      unfold step at ok
      omega
    | @step i ai ih =>
      intro jb
      change a+1 ≤ i at ai
      change s (i+1) = 1
      have e := ih (by omega)
      have ok := h.next i (by omega) (no _ (by omega) jb)
      unfold step at ok
      omega
  exact pos b ab (by omega)

-- Z is the common zero relation. This interface is symmetric under
-- exchanging axes and negating signs.
structure Strip (N : Nat) (X Y : Nat → Prop) (Z : Nat → Nat → Prop) : Prop where
  span : ∀ a b, a < b → b < N → X a → X b → ∀ j, j < N →
    ∃ i, a ≤ i ∧ i < b ∧ Z i j
  unique : ∀ i, i < N → ∀ a b, a < b → b < N →
    (∀ j, a < j → j ≤ b → ¬Y j) → Z i a → ¬Z i b

theorem strips {g : Nat → Nat → Int}
    (rows : ∀ j, j < N → Line N X (fun i => g i j))
    (cols : ∀ i, i < N → Line N Y (fun j => -g i j)) :
    Strip N X Y (fun i j => g i j = 0) := by
  constructor
  · intro a b ab bn xa xb j jn
    exact hit (rows j jn) ab bn xa xb
  · intro i inb a b ab bn no za zb
    have r := once (cols i inb) ab bn no (by simp [za])
    simp [zb] at r

variable {Z W : Nat → Nat → Prop}

/-- More rows than the gap between two column marks force an intervening
    row mark. There is no condition on whether the first row is marked. -/
theorem cross (s : Strip N X Y Z) {a b c len : Nat} (xa : X a) (xb : X b)
    (ab : a < b) (bn : b < N) (room : c+len ≤ N) (gap : b-a < len) :
    ∃ j, c < j ∧ j < c+len ∧ Y j := by
  classical
  by_contra none
  have h (j : Fin len) : ∃ i : Fin (b-a), Z (a+i.val) (c+j.val) := by
    obtain ⟨i,ai,ib,z⟩ := s.span a b ab bn xa xb (c+j.val) (by omega)
    exact ⟨⟨i-a,by omega⟩,by simpa only [Nat.add_sub_of_le ai] using z⟩
  let f := fun j => (h j).choose
  have sep (j k : Fin len) (lt : j.val < k.val) (same : f j = f k) : False := by
    have fj : Z (a+(f j).val) (c+j.val) := (h j).choose_spec
    rw [same] at fj
    exact s.unique _ (by omega) _ _ (by omega) (by omega)
      (fun y l u mark => none ⟨y, by omega, by omega, mark⟩) fj (h k).choose_spec
  have inj : Function.Injective f := by
    intro j k eq
    rcases Nat.lt_trichotomy j.val k.val with lt | equal | gt
    · exact (sep j k lt eq).elim
    · exact Fin.ext equal
    · exact (sep k j gt eq.symm).elim
  have card := Fintype.card_le_of_injective f inj
  simp only [Fintype.card_fin] at card
  omega

/-- The geometric premise follows by choosing consecutive marks between
    each given pair. Such a rectangle would have short width and would
    therefore contain an accepting computation below L. -/
def NoBox (N L : Nat) (X Y : Nat → Prop) : Prop :=
  ∀ a b c d, a < b → b < N → b-a < L → c < d → d < N →
    X a → X b → Y c → Y d → False

variable {L : Nat}

theorem far (s : Strip N X Y Z) (big : 2*L ≤ N) (none : NoBox N L X Y)
    {a b : Nat} (ab : a < b) (bn : b < N) (small : b-a < L) (xa : X a) (xb : X b) :
    False := by
  obtain ⟨c,_,cl,yc⟩ := cross s (c := 0) (len := L) xa xb ab bn (by omega) small
  obtain ⟨d,ld,dn,yd⟩ := cross s (c := L) (len := L) xa xb ab bn (by omega) small
  exact none a b c d ab bn small (by omega) (by omega) xa xb yc yd

/-- Choose the axis along which the two windows have different offsets.
    'same' follows from equality of windows and invariance of X in the
    other direction. A simultaneous displacement along that other axis
    is allowed. The extracted T by T patch lies in the FIRST window. -/
theorem crop (s : Strip N X Y Z) (v : Strip N Y X W) (big : 2*L ≤ N)
    (none : NoBox N L X Y) {a b c T : Nat} (ab : a ≠ b)
    (ax : a < L) (bx : b < L)
    (sizeA : a+2*T ≤ N) (sizeB : b+2*T ≤ N) (sizeC : c+2*T ≤ N)
    (same : ∀ i, i < 2*T → (X (a+i) ↔ X (b+i))) :
    ∃ d, c ≤ d ∧ d+T ≤ c+2*T ∧ (∀ i, i < T → ¬X (a+i)) ∧
      (∀ j, j < T → ¬Y (d+j)) := by
  have clear : ∀ i, i < 2*T → ¬X (a+i) := by
    intro i hi xa
    have xb := (same _ hi).mp xa
    by_cases lt : a < b
    · exact far s big none (by omega) (by omega) (by omega) xa xb
    · exact far s big none (by omega) (by omega) (by omega) xb xa
  by_cases cut : ∃ j, j < T ∧ Y (c+j)
  · obtain ⟨j,hj,mark⟩ := cut
    refine ⟨c+T, by omega, by omega, fun i hi => clear i (by omega), ?_⟩
    intro i hi wrong
    obtain ⟨p,lo,up,x⟩ := cross v (c := a) (len := 2*T) mark wrong
      (by omega) (by omega) sizeA (by omega)
    exact clear (p-a) (by omega) (by simpa only [Nat.add_sub_of_le lo.le] using x)
  · exact ⟨c, by omega, by omega, fun i hi => clear i (by omega),
      fun j hj m => cut ⟨j,hj,m⟩⟩

#print axioms hit
#print axioms once
#print axioms strips
#print axioms cross
#print axioms far
#print axioms crop
end CutWindow
