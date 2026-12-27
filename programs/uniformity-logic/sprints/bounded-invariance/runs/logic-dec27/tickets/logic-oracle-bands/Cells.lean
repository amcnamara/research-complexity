import Std.Tactic

namespace BandCells

/-- Endpoints are inclusive. a is the first positive integer of this
    binary length, m the number of cells, b their width, f the denominator. -/
theorem radius (a m b f n : Nat) (pos : 0 < f) (split : a = b*m)
    (lo : a ≤ n) (hi : n < 2*a)
    (roundup : f ≤ m ∨ b = 1) (rounddown : m < 2*f) :
    b ≤ n / f + 1 ∧ n / f < 4*b := by
  constructor
  · rcases roundup with h | h
    · have fits : b ≤ n / f := by
        apply (Nat.le_div_iff_mul_le pos).mpr
        exact Nat.le_trans (Nat.mul_le_mul_left b h) (split ▸ lo)
      omega
    · rw [h]
      exact Nat.succ_le_succ (Nat.zero_le _)
  · apply (Nat.div_lt_iff_lt_mul pos).mpr
    have scale := Nat.mul_le_mul_left b (Nat.le_of_lt rounddown)
    rw [← Nat.mul_assoc, Nat.mul_comm b 2, Nat.mul_assoc] at scale
    rw [Nat.mul_assoc]
    omega

def inside (n r x : Nat) : Prop := n ≤ x ∧ x ≤ n+r

theorem endpoints (n r a b lo hi : Nat) (S : Nat → Prop)
    (wide : b ≤ r+1) (left : a ≤ lo) (right : hi < a+b)
    (yesLo : S lo) (yesHi : S hi)
    (ordered : ∀ x, S x → lo ≤ x ∧ x ≤ hi) :
    (∃ x, S x ∧ inside n r x) ↔ inside n r lo ∨ inside n r hi := by
  constructor
  · rintro ⟨x, hx, inx⟩
    have h := ordered x hx
    unfold inside at *
    omega
  · rintro (h | h)
    · exact ⟨lo, yesLo, h⟩
    · exact ⟨hi, yesHi, h⟩

def start (a b i : Nat) := a + (5*b)*i

abbrev Pattern := Nat → Option Nat

/-- Realization throughout this length and the next. No restriction is
    needed on other lengths. c is the number of designated cells. -/
structure Realizes (a b c : Nat) (pat : Pattern) (L : Nat → Prop) : Prop where
  fit : ∀ i, i < c → start a b i + b ≤ 2*a
  valid : ∀ i u, pat i = some u → i < c ∧ u < b
  law : ∀ x, a ≤ x → x < 4*a →
    (L x ↔ ∃ i u, pat i = some u ∧ x = start a b i + u)

def hit (L : Nat → Prop) (f n : Nat) : Prop :=
  ∃ x, L x ∧ inside n (n/f) x

variable {a b c f : Nat} {pat : Pattern} {L : Nat → Prop}

theorem atPoint (h : Realizes a b c pat L) {i u : Nat} (yes : pat i = some u) :
    hit L f (start a b i + u) := by
  obtain ⟨si, su⟩ := h.valid i u yes
  have fits := h.fit i si
  have lower : a ≤ start a b i := Nat.le_add_right _ _
  refine ⟨start a b i + u, ?_, ?_⟩
  · exact (h.law _ (by omega) (by omega)).mpr ⟨i, u, yes, rfl⟩
  · exact ⟨Nat.le_refl _, Nat.le_add_right _ _⟩

theorem sameCell (a b i v j u : Nat) (vIn : v < b) (uIn : u < b)
    (le : start a b i + v ≤ start a b j + u)
    (near : start a b j + u < start a b i + v + 4*b) : i = j := by
  unfold start at *
  rcases Nat.lt_trichotomy i j with lt | eq | gt
  · have h := Nat.mul_le_mul_left (5*b) lt
    rw [Nat.mul_succ] at h
    omega
  · exact eq
  · have h := Nat.mul_le_mul_left (5*b) gt
    rw [Nat.mul_succ] at h
    omega

theorem decode (h : Realizes a b c pat L)
    (short : ∀ n, a ≤ n → n < 2*a → n / f < 4*b)
    {i v : Nat} (si : i < c) (sv : v < b)
    (yes : hit L f (start a b i + v)) :
    ∃ u, pat i = some u ∧ v ≤ u := by
  obtain ⟨x, hx, xlo, xhi⟩ := yes
  have fit := h.fit i si
  have left : a ≤ start a b i := Nat.le_add_right _ _
  have shortHere := short (start a b i + v) (by omega) (by omega)
  have half := Nat.div_le_self (start a b i + v) f
  obtain ⟨j,u,pj,e⟩ := (h.law x (by omega) (by omega)).mp hx
  have eq := sameCell a b i v j u sv (h.valid j u pj).2 (by omega) (by omega)
  subst j
  exact ⟨u, pj, by omega⟩

/-- The same vector of answers on starts in designated cells determines
    the entire pattern, including empty cells. -/
theorem injective {pat' : Pattern} {L' : Nat → Prop}
    (h : Realizes a b c pat L) (h' : Realizes a b c pat' L')
    (short : ∀ n, a ≤ n → n < 2*a → n / f < 4*b)
    (equal : ∀ i, i < c → ∀ u, u < b →
      (hit L f (start a b i + u) ↔ hit L' f (start a b i + u))) :
    pat = pat' := by
  funext i
  have forward : ∀ u, pat i = some u → ∃ v, pat' i = some v ∧ u ≤ v := by
    intro u yes
    obtain ⟨si,su⟩ := h.valid _ _ yes
    exact decode h' short si su ((equal i si u su).mp (atPoint h yes))
  have back : ∀ v, pat' i = some v → ∃ u, pat i = some u ∧ v ≤ u := by
    intro v yes
    obtain ⟨si,sv⟩ := h'.valid _ _ yes
    exact decode h short si sv ((equal i si v sv).mpr (atPoint h' yes))
  cases hp : pat i with
  | none =>
    cases hp' : pat' i with
    | none => rfl
    | some v =>
      obtain ⟨u,hu,_⟩ := back v hp'
      rw [hp] at hu
      contradiction
  | some u =>
    obtain ⟨v,pv,uv⟩ := forward u hp
    obtain ⟨w,pw,vw⟩ := back v pv
    rw [hp] at pw
    have e := Option.some.inj pw
    rw [pv, show u = v by omega]

#print axioms injective
#print axioms radius
#print axioms endpoints
#print axioms decode

end BandCells
