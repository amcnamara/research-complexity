/-!
Reciprocity of the prefix construction. Active bank indices are 1 through n.
The fixed positive word w has no old partner and all its bank pairs stay internal.
-/
namespace PrefixBank
open scoped Classical

inductive Port (W : Type) where
  | old (v : W)
  | head (v : W) (i : Nat)
  | tail (v : W) (i : Nat)

structure Data (W : Type) where
  n : Nat
  nonzero : 0 < n
  w : W
  sign : W → Bool
  positive : sign w = true
  ok : W → Nat → Prop
  empty : ∀ v, ok v 0
  down : ∀ v i, 1 ≤ i → i ≤ n → ok v i → ok v (i-1)
  chosen : ∀ i, i ≤ n → ok w i
  G : W → W
  base : ∀ v, v ≠ w → G v ≠ w ∧ G (G v) = v ∧ sign (G v) = !sign v
  F : Nat → W → W
  flip : ∀ i v, 1 ≤ i → i ≤ n → ok v (i-1) → ¬ok v i →
    ok (F i v) (i-1) ∧ ¬ok (F i v) i ∧ F i (F i v) = v ∧ sign (F i v) = !sign v

variable {W : Type}
open Port
namespace Data
variable (d : Data W)

def real : Port W → Prop
  | old v => d.ok v d.n
  | head _ i | tail _ i => 1 ≤ i ∧ i ≤ d.n

def plus : Port W → Bool
  | old v | head v _ => d.sign v
  | tail v _ => !d.sign v

noncomputable def mate : Port W → Port W
  | old v => if v = d.w then old v else tail v d.n
  | head v i =>
    if v = d.w ∨ ¬d.ok v (i-1) then tail v i
    else if i = 1 then head (d.G v) 1 else tail v (i-1)
  | tail v i =>
    if v = d.w ∨ ¬d.ok v (i-1) then head v i
    else if d.ok v i then
      if i = d.n then old v else head v (i+1)
    else tail (d.F i v) i

theorem survivor :
    d.real (old d.w) ∧ d.plus (old d.w) = true ∧ d.mate (old d.w) = old d.w := by
  simp [real, plus, mate, d.positive, d.chosen]

theorem covered (p : Port W) (existsPort : d.real p) (other : p ≠ old d.w) :
    d.real (d.mate p) ∧ d.mate p ≠ old d.w ∧
    d.mate (d.mate p) = p ∧ d.plus (d.mate p) = !d.plus p := by
  have hn : 1 ≤ d.n := d.nonzero
  cases p with
  | old v =>
    have hv : v ≠ d.w := fun h => other (congrArg old h)
    have ok : d.ok v d.n := existsPort
    have prev := d.down v d.n hn (Nat.le_refl _) ok
    simp [real, plus, mate, hv, ok, prev, hn]
  | head v i =>
    obtain ⟨lo, hi⟩ := (show 1 ≤ i ∧ i ≤ d.n from existsPort)
    by_cases self : v = d.w ∨ ¬d.ok v (i-1)
    · simp only [mate, if_pos self, plus, real]
      simp [lo, hi]
    have clean : v ≠ d.w ∧ d.ok v (i-1) :=
      ⟨fun h => self (.inl h), Classical.byContradiction fun h => self (.inr h)⟩
    obtain ⟨hv, ok⟩ := clean
    by_cases one : i = 1
    · subst i
      obtain ⟨ne, back, opp⟩ := d.base v hv
      simp [mate, real, plus, hv, ne, back, opp, d.empty, hn]
    · have prev := d.down v (i-1) (by omega) (by omega) ok
      have lt : i-1 ≠ d.n := by omega
      have a : 1 ≤ i-1 := by omega
      have b : i-1 ≤ d.n := by omega
      have c : i-1+1 = i := by omega
      simp [mate, real, plus, hv, ok, one, prev, lt, a, b, c]
  | tail v i =>
    obtain ⟨lo, hi⟩ := (show 1 ≤ i ∧ i ≤ d.n from existsPort)
    by_cases self : v = d.w ∨ ¬d.ok v (i-1)
    · simp only [mate, if_pos self, plus, real]
      simp [lo, hi]
    have clean : v ≠ d.w ∧ d.ok v (i-1) :=
      ⟨fun h => self (.inl h), Classical.byContradiction fun h => self (.inr h)⟩
    obtain ⟨hv, prev⟩ := clean
    by_cases ok : d.ok v i
    · by_cases last : i = d.n
      · subst i
        simp [mate, real, plus, hv, ok, prev]
      · have a : i+1 ≤ d.n := by omega
        have b : i+1 ≠ 1 := by omega
        simp [mate, real, plus, hv, ok, prev, last, a, b]
    · obtain ⟨pre, bad, back, opp⟩ := d.flip i v lo hi prev ok
      have ne : d.F i v ≠ d.w := by
        intro eq
        rw [eq] at bad
        exact bad (d.chosen i hi)
      simp [mate, real, plus, hv, prev, ok, pre, bad, ne, back, opp, lo, hi]

#print axioms survivor
#print axioms covered
end Data
end PrefixBank
