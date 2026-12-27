import Std

/-! An independent check of the block geometry. Ranks run from 0 to n-1
in the genuine successor of blocks. There is no assumed layout, height,
or column count. Rank arithmetic is only used in the proof. -/

namespace BlockRanks

abbrev Rel := Nat → Nat → Prop
def Out (R : Rel) (x : Nat) : Prop := ∃ y, R x y
def Into (R : Rel) (y : Nat) : Prop := ∃ x, R x y

/-- Consequences of local tests, at ranks. Left means no incoming H,
right no outgoing H, top no incoming V, bottom no outgoing V.
The final two fields are the actual wrap range and one commutation inclusion. -/
structure Local (n : Nat) (H V W : Rel) : Prop where
  pos : 0 < n
  hEnd : ∀ i j, H i j → i + 1 < n ∧ j < n
  hShift : ∀ i j, H i j → j + 1 < n → H (i+1) (j+1)
  hInj : ∀ a b j, H a j → H b j → a = b
  vStep : ∀ i j, V i j → j = i + 1 ∧ j < n
  corner : ∀ a b, a < n → b < n → ¬Into H a → ¬Into V a →
    ¬Into H b → ¬Into V b → a = b
  left : ∀ i j, V i j → (Into H i ↔ Into H j)
  right : ∀ i j, V i j → (Out H i ↔ Out H j)
  bottom : ∀ i j, H i j → (Out V i ↔ Out V j)
  wFun : ∀ i a b, W i a → W i b → a = b
  wSource : ∀ i j, W i j → i < n ∧ ¬Out H i ∧ Out V i
  wRange : ∀ j, Into W j ↔ j < n ∧ ¬Into H j ∧ Into V j
  wShift : ∀ i j k, W i j → V j k → ∃ a, V i a ∧ W a k

variable {n h : Nat} {H V W : Rel}

def Horizontal (n h : Nat) (H : Rel) : Prop :=
  ∀ i j, H i j ↔ j = i + h ∧ j < n

def Vertical (n h : Nat) (V : Rel) : Prop :=
  ∀ i j, V i j ↔ j = i + 1 ∧ j < n ∧ j % h ≠ 0

def Wrap (n h : Nat) (W : Rel) : Prop :=
  ∀ i j, W i j ↔ n ≤ i + h ∧ i + 1 < n ∧ j + n = i + h + 1

private theorem carry (s : Local n H V W) {i j} (e : H i j)
    (d : Nat) (b : j + d < n) : H (i+d) (j+d) := by
  induction d with
  | zero => exact e
  | succ d ih => exact s.hShift _ _ (ih (by omega)) b

private theorem terminal (s : Local n H V W) {i j} (e : H i j) :
    H (i + (n-1-j)) (n-1) ∧ i < j := by
  have hj := (s.hEnd i j e).2
  have f := carry s e (n-1-j) (by omega)
  rw [show j + (n-1-j) = n-1 by omega] at f
  exact ⟨f, by have := (s.hEnd _ _ f).1; omega⟩

private theorem interior (s : Local n H V W) {x} (p : 0 < x) (b : x < n)
    (l : ¬Into H x) : Into V x := by
  by_cases v : Into V x
  · exact v
  have h0 : ¬Into H 0 := by
    rintro ⟨i, e⟩
    have := (terminal s e).2
    omega
  have v0 : ¬Into V 0 := by
    rintro ⟨i, e⟩
    have := (s.vStep _ _ e).1
    omega
  have := s.corner 0 x s.pos b h0 v0 l v
  omega

/-- A positive horizontal source has a smaller horizontal source.
In particular one cannot insert a prefix before all horizontal links. -/
private theorem atZero (s : Local n H V W) {x} (src : Out H x) : Out H 0 := by
  induction x using Nat.strongRecOn with
  | ind x ih =>
    by_cases z : x = 0
    · subst x; exact src
    by_cases l : Into H x
    · obtain ⟨a, e⟩ := l
      exact ih a (terminal s e).2 ⟨x, e⟩
    obtain ⟨j, e⟩ := src
    have := (s.hEnd _ _ e).1
    obtain ⟨a, v⟩ := interior s (by omega) (by omega) l
    have := (s.vStep _ _ v).1
    exact ih a (by omega) ((s.right _ _ v).mpr ⟨j, e⟩)

theorem horizontal (s : Local n H V W) :
    ∃ h, 0 < h ∧ h ≤ n ∧ Horizontal n h H := by
  by_cases start : Out H 0
  · obtain ⟨h, e⟩ := start
    have hh := (s.hEnd _ _ e).2
    have first := terminal s e
    refine ⟨h, first.2, by omega, ?_⟩
    intro i j
    constructor
    · intro f
      have := s.hInj _ _ _ first.1 (terminal s f).1
      have := (s.hEnd _ _ f).2
      omega
    · rintro ⟨rfl, b⟩
      simpa [Nat.add_comm] using carry s e i (by omega)
  · refine ⟨n, s.pos, Nat.le_refl n, ?_⟩
    intro i j
    constructor
    · intro f
      exact (start (atZero s ⟨j, f⟩)).elim
    · omega

private theorem columnZero (u : Horizontal n h H) {j} (b : j < n) :
    ¬Into H j ↔ j < h := by
  constructor
  · intro no
    by_cases p : j < h
    · exact p
    exact (no ⟨j-h, (u _ _).mpr ⟨by omega, b⟩⟩).elim
  · rintro p ⟨i, e⟩
    have := (u i j).mp e
    omega

private theorem down (s : Local n H V W) (pos : 0 < h) (le : h ≤ n) (u : Horizontal n h H)
    {i} (b : i < n) : Out V i ↔ (i+1) % h ≠ 0 := by
  induction i using Nat.strongRecOn with
  | ind i ih =>
    by_cases a : i < h
    · have l := (columnZero u b).mpr a
      by_cases e : i+1 < h
      · have bound : i+1 < n := by omega
        obtain ⟨k, v⟩ := interior s (by omega) bound ((columnZero u bound).mpr e)
        have := (s.vStep _ _ v).1
        rw [show k = i by omega] at v
        rw [Nat.mod_eq_of_lt e]
        exact iff_of_true ⟨i+1, v⟩ (by omega)
      · have hi : i+1 = h := by omega
        rw [hi, Nat.mod_self]
        constructor
        · rintro ⟨j, v⟩
          have step := s.vStep _ _ v
          have lt := (columnZero u step.2).mp (fun x => l ((s.left _ _ v).mpr x))
          omega
        · intro impossible
          exact (impossible rfl).elim
    · have e := (u (i-h) i).mpr ⟨by omega, b⟩
      have prev := ih (i-h) (by omega) (by omega)
      have eq : (i+1) % h = (i-h+1) % h := by
        rw [show i+1 = (i-h+1)+h by omega, Nat.add_mod_right]
      rw [eq]
      exact (s.bottom _ _ e).symm.trans prev

theorem vertical (s : Local n H V W) (pos : 0 < h) (le : h ≤ n)
    (u : Horizontal n h H) : h ∣ n ∧ Vertical n h V := by
  constructor
  · apply Nat.dvd_of_mod_eq_zero
    have np := s.pos
    have d := down s pos le u (i := n-1) (by omega)
    rw [show n-1+1 = n by omega] at d
    by_cases z : n % h = 0
    · exact z
    obtain ⟨j, v⟩ := d.mpr z
    have := s.vStep _ _ v
    omega
  · intro i j
    constructor
    · intro v
      obtain ⟨rfl, b⟩ := s.vStep _ _ v
      exact ⟨rfl, b, (down s pos le u (i := i) (by omega)).mp ⟨_, v⟩⟩
    · rintro ⟨rfl, b, r⟩
      obtain ⟨k, v⟩ := (down s pos le u (i := i) (by omega)).mpr r
      rw [← (s.vStep _ _ v).1]
      exact v

private theorem wBounds (s : Local n H V W) (u : Horizontal n h H)
    {i j} (e : W i j) : n ≤ i+h ∧ i+1 < n := by
  obtain ⟨_, no, k, v⟩ := s.wSource _ _ e
  have b := s.vStep _ _ v
  have : ¬i+h < n := fun p => no ⟨i+h, (u _ _).mpr ⟨rfl, p⟩⟩
  omega

private theorem wCarry (s : Local n H V W) (le : h ≤ n) (v : Vertical n h V)
    {i j} (e : W i j) (d : Nat) (b : j+d < h) : W (i+d) (j+d) := by
  induction d with
  | zero => exact e
  | succ d ih =>
    have step : V (j+d) (j+d+1) := by
      apply (v _ _).mpr
      rw [Nat.mod_eq_of_lt (show j+d+1 < h by omega)]
      exact ⟨rfl, by omega, by omega⟩
    obtain ⟨k, f, w⟩ := s.wShift _ _ _ (ih (by omega)) step
    rw [(s.vStep _ _ f).1] at w
    exact w

/-- Some edge hits rank one when h > 1. Shift this edge until its
target is h-1. The shifted source cannot be the bottom rank, so the
original source had to be n-h. This also pins down every later wrap. -/
theorem wrap (s : Local n H V W) (le : h ≤ n)
    (u : Horizontal n h H) (v : Vertical n h V) : Wrap n h W := by
  have all : ∀ i, n ≤ i+h → i+1 < n → W i (i+h+1-n) := by
    intro i a b
    have one : V 0 1 :=
      (v 0 1).mpr ⟨rfl, by omega, by rw [Nat.mod_eq_of_lt (show 1 < h by omega)]; omega⟩
    have left := (columnZero u (j := 1) (by omega)).mpr (by omega)
    obtain ⟨k, e⟩ := (s.wRange 1).mpr ⟨by omega, left, 0, one⟩
    have low := wBounds s u e
    have high := wBounds s u (wCarry s le v e (h-2) (by omega))
    have initial : k = n-h := by omega
    have f := wCarry s le v e (i-k) (by omega)
    rw [show k + (i-k) = i by omega, show 1+(i-k) = i+h+1-n by omega] at f
    exact f
  intro i j
  constructor
  · intro e
    obtain ⟨a, b⟩ := wBounds s u e
    have := s.wFun _ _ _ e (all i a b)
    omega
  · rintro ⟨a, b, c⟩
    rw [show j = i+h+1-n by omega]
    exact all i a b

/-- The only possible geometry is column order for the successor and
row order for the edge relation, at whole block resolution. -/
theorem layout (s : Local n H V W) :
    ∃ h, 0 < h ∧ h ≤ n ∧ h ∣ n ∧ Horizontal n h H ∧ Vertical n h V ∧ Wrap n h W := by
  obtain ⟨h, pos, le, u⟩ := horizontal s
  obtain ⟨dv, v⟩ := vertical s pos le u
  exact ⟨h, pos, le, dv, u, v, wrap s le u v⟩

#print axioms horizontal
#print axioms vertical
#print axioms wrap
#print axioms layout

end BlockRanks
