import Mathlib.Data.Matrix.Rank
import Mathlib.Data.ZMod.Basic

/- Ternary constraints, Boolean words, binary leaf rank.
   Four additive conditions allow a changed background in both orientations. -/
namespace Ternary
open Finset
abbrev W (n : ℕ) := Fin n → ZMod 3
abbrev T (t : ℕ) := Fin t → ZMod 3
abbrev Form (n t : ℕ) := W n →+ T t
variable {n t : ℕ}

/-- The discrete derivative of a quadratic in either input is affine on the pair. -/
structure Test (n t : ℕ) where
  q : W n → W n → T t
  rr : W n → Form n t
  rc : W n → Form n t
  cr : W n → Form n t
  cc : W n → Form n t
  row : ∀ d x y u v, q (u+d) v - q u v =
    q (x+d) y - q x y + (rr d (u-x) + rc d (v-y))
  col : ∀ d x y u v, q u (v+d) - q u v =
    q x (y+d) - q x y + (cr d (u-x) + cc d (v-y))

variable (P : Test n t)

def guards (d : W n) := [P.rr d, P.rc d, P.cr d, P.cc d]
def same (L : List (Form n t)) (x u : W n) := ∀ f ∈ L, f u = f x

theorem duplicate {u v x d : W n}
    (ux : same (guards P d) x u) (vx : same (guards P d) x v)
    (xx : P.q x x = 0) (yx : P.q (x+d) x = 0)
    (xy : P.q x (x+d) = 0) (yy : P.q (x+d) (x+d) = 0)
    (uv : P.q u v = 0) :
    P.q (u+d) v = 0 ∧ P.q u (v+d) = 0 ∧ P.q (u+d) (v+d) = 0 := by
  have rows := P.row d x x u v
  have cols := P.col d x x u v
  have joint := P.col d (x+d) x (u+d) v
  have rr := ux (P.rr d) (by simp [guards])
  have rc := vx (P.rc d) (by simp [guards])
  have cr := ux (P.cr d) (by simp [guards])
  have cc := vx (P.cc d) (by simp [guards])
  simp [map_sub, rr, rc, xx, yx, uv] at rows
  simp [map_sub, cr, cc, xx, xy, uv] at cols
  simp [map_sub, cr, cc, yy, yx, rows] at joint
  exact ⟨rows, cols, joint⟩

def bits (u : W n) := ∀ i, u i = 0 ∨ u i = 1

def allowed (U : Finset (Fin n)) (L : List (Form n t)) (b u : W n) :=
  bits u ∧ (∀ i ∉ U, u i = b i) ∧ same L b u

def diff (x y : W n) := univ.filter (fun i => x i ≠ y i)

/-- This step is supplied either by a small fresh pool or a crowded ball. -/
def near (U : Finset (Fin n)) (L : List (Form n t)) (b : W n) (p : ℕ) :=
  ∃ x y, allowed U L b x ∧ allowed U L b y ∧ x ≠ y ∧ (diff x y).card ≤ p ∧
    P.q x x = 0 ∧ P.q x y = 0 ∧ P.q y x = 0 ∧ P.q y y = 0

theorem advance (U : Finset (Fin n)) (L : List (Form n t)) (b x y : W n)
    (hx : allowed U L b x) (hy : allowed U L b y) (hne : x ≠ y)
    (xx : P.q x x = 0) (xy : P.q x y = 0) (yx : P.q y x = 0) (yy : P.q y y = 0)
    (S : Finset (W n))
    (hs : ∀ u ∈ S, allowed (U \ diff x y) (guards P (y-x) ++ L) x u)
    (all : ∀ u ∈ S, ∀ v ∈ S, P.q u v = 0) :
    ∃ R : Finset (W n), R.card = 2 * S.card ∧
      (∀ u ∈ R, allowed U L b u) ∧ ∀ u ∈ R, ∀ v ∈ R, P.q u v = 0 := by
  let d := y-x
  have yd : x+d = y := add_sub_cancel _ _
  let f : W n → W n := fun u => u+d
  have fixed (u) (h : u ∈ S) (i) (hi : x i ≠ y i) : u i = x i :=
    (hs u h).2.1 i (by simp [diff, hi])
  have moved (u) (h : u ∈ S) (i) (hi : x i ≠ y i) : f u i = y i := by
    simp [f, d, fixed u h i hi]
  have left (u) (h : u ∈ S) : allowed U L b u := by
    refine ⟨(hs u h).1, fun i hi => ?_, fun l hl => ?_⟩
    · exact ((hs u h).2.1 i (by simp [hi])).trans (hx.2.1 i hi)
    · exact ((hs u h).2.2 l (by simp [hl])).trans (hx.2.2 l hl)
  have right (u) (h : u ∈ S) : allowed U L b (f u) := by
    refine ⟨fun i => ?_, fun i hi => ?_, fun l hl => ?_⟩
    · by_cases eq : x i = y i
      · simpa [f, d, eq] using (left u h).1 i
      rw [moved u h i eq]
      exact hy.1 i
    · simp [f, d, hx.2.1 i hi, hy.2.1 i hi, (left u h).2.1 i hi]
    · simp [f, d, map_sub, hx.2.2 l hl, hy.2.2 l hl, (left u h).2.2 l hl]
  have sep : Disjoint S (S.image f) := by
    obtain ⟨i,hi⟩ := Function.ne_iff.mp hne
    apply disjoint_left.mpr
    intro z hz hz'
    obtain ⟨u,hu,rfl⟩ := mem_image.mp hz'
    exact hi ((fixed _ hz i hi).symm.trans (moved u hu i hi))
  have four (u) (hu : u ∈ S) (v) (hv : v ∈ S) :
      P.q (f u) v = 0 ∧ P.q u (f v) = 0 ∧ P.q (f u) (f v) = 0 :=
    duplicate P (d := d) (x := x)
      (fun l hl => (hs u hu).2.2 l (List.mem_append_left _ hl))
      (fun l hl => (hs v hv).2.2 l (List.mem_append_left _ hl))
      xx (by rwa [yd]) (by rwa [yd]) (by rwa [yd]) (all u hu v hv)
  refine ⟨S ∪ S.image f, ?_, ?_, ?_⟩
  · rw [card_union_of_disjoint sep, card_image_of_injective _ (show Function.Injective f from
      fun _ _ h => add_right_cancel h), two_mul]
  · simp only [mem_union, mem_image]
    rintro _ (h|⟨u,h,rfl⟩)
    · exact left _ h
    · exact right u h
  · simp only [mem_union, mem_image]
    rintro _ (hu|⟨u,hu,rfl⟩) _ (hv|⟨v,hv,rfl⟩)
    · exact all _ hu _ hv
    · exact (four _ hu v hv).2.1
    · exact (four u hu _ hv).1
    · exact (four u hu v hv).2.2

#print axioms advance

/-- The numeric bounds on the particular polynomial test enter here.
    The input b is a feasible base. The pair need not include b. -/
def Supply (h : ℕ) (spent : ℕ → ℕ) : Prop :=
  ∀ j < h, ∀ U : Finset (Fin n), n ≤ U.card + spent j →
  ∀ L : List (Form n t), L.length = 4*j →
  ∀ b, bits b → P.q b b = 0 → ∃ p, spent j + p ≤ spent (j+1) ∧ near P U L b p

theorem squares {h : ℕ} {spent : ℕ → ℕ} (enough : Supply P h spent)
    (r j : ℕ) (count : j + r = h) (U : Finset (Fin n)) (space : n ≤ U.card + spent j)
    (L : List (Form n t)) (len : L.length = 4*j)
    (b : W n) (hb : bits b) (bb : P.q b b = 0) :
    ∃ S : Finset (W n), S.card = 2^r ∧ (∀ x ∈ S, allowed U L b x) ∧
      ∀ x ∈ S, ∀ y ∈ S, P.q x y = 0 := by
  induction r generalizing j U L b with
  | zero =>
    refine ⟨{b}, by simp, ?_, ?_⟩
    · simpa using (show allowed U L b b from ⟨hb, fun _ _ => rfl, fun _ _ => rfl⟩)
    · simpa using bb
  | succ r ih =>
    obtain ⟨p,cost,x,y,hx,hy,ne,small,xx,xy,yx,yy⟩ :=
      enough j (by omega) U space L len b hb bb
    have room : n ≤ (U \ diff x y).card + spent (j+1) := by
      have le := card_le_card (show U ⊆ (U \ diff x y) ∪ diff x y by
        intro i hi
        by_cases g : i ∈ diff x y <;> simp [hi,g])
      have bound := le.trans (card_union_le _ _)
      omega
    have length : (guards P (y-x) ++ L).length = 4*(j+1) := by
      simp [guards, len]
      omega
    obtain ⟨S,card,hs,all⟩ := ih (j+1) (by omega) _ room _ length x hx.1 xx
    obtain ⟨R,size,hr,good⟩ := advance P U L b x y hx hy ne xx xy yx yy S hs all
    exact ⟨R, by rw [size, card, pow_succ'], hr, good⟩

abbrev Binary := ZMod 2

/-- The leaf may have arbitrary outputs wherever the trit path is missed.
    Only a reached square crosses to rank in characteristic two. -/
theorem bond {h D : ℕ} {spent : ℕ → ℕ} (enough : Supply P h spent)
    (b : W n) (hb : bits b) (bb : P.q b b = 0)
    (u : W n → Fin D → Binary) (v : Fin D → W n → Binary)
    (exactLeaf : ∀ x y, bits x → bits y → P.q x y = 0 →
      (∑ i, u x i * v i y) = if x = y then 1 else 0) : 2^h ≤ D := by
  classical
  obtain ⟨S,size,hs,good⟩ := squares P enough h 0 (by simp) univ (by simp) [] rfl b hb bb
  let A : Matrix (↥S) (Fin D) Binary := Matrix.of (fun x i => u x.val i)
  let B : Matrix (Fin D) (↥S) Binary := Matrix.of (fun i y => v i y.val)
  have eye : A * B = 1 := by
    ext x y
    rw [Matrix.mul_apply, Matrix.one_apply]
    simpa [A, B, Subtype.ext_iff] using
      exactLeaf _ _ (hs _ x.property).1 (hs _ y.property).1 (good _ x.property _ y.property)
  have bound := (Matrix.rank_mul_le_left A B).trans A.rank_le_card_width
  rw [eye, Matrix.rank_one] at bound
  simpa [size] using bound

#print axioms bond

section Ball
/-- Count incidences between candidates and centers. -/
theorem crowd {X : Type} (A C : Finset X) (B : X → X → Prop)
    [DecidableRel B] {v R : ℕ}
    (volume : ∀ x ∈ A, v ≤ (C.filter fun c => B c x).card)
    (big : C.card * R < A.card * v) :
    ∃ c ∈ C, R < (A.filter (B c)).card := by
  by_contra! small
  have key : A.card * v ≤ C.card * R := by
    calc
      A.card * v = ∑ _x ∈ A, v := by simp
      _ ≤ ∑ x ∈ A, (C.filter fun c => B c x).card := sum_le_sum volume
      _ = ∑ c ∈ C, (A.filter (B c)).card := by
        simp only [card_filter]
        rw [sum_comm]
      _ ≤ ∑ _c ∈ C, R := sum_le_sum small
      _ = C.card * R := by simp
  exact (not_le.mpr big) key

def bothWays (Y : Finset (W n)) : Matrix (↥Y) (↥Y) (ZMod 3) :=
  Matrix.of fun x y => if P.q x.val y.val = 0 ∧ P.q y.val x.val = 0 then 1 else 0

/-- Only this rank is over the probe field. A ball too large for it
    must contain *two* points whose cross entries are reached. -/
theorem supplyStep (U : Finset (Fin n)) (L : List (Form n t)) (b : W n)
    (A C : Finset (W n)) (B : W n → W n → Prop) [DecidableRel B] {v R p : ℕ}
    (valid : ∀ x ∈ A, allowed U L b x ∧ P.q x x = 0)
    (volume : ∀ x ∈ A, v ≤ (C.filter fun c => B c x).card)
    (big : C.card * R < A.card * v)
    (diam : ∀ c ∈ C, ∀ x y, B c x → B c y → (diff x y).card ≤ p)
    (low : ∀ c ∈ C, (bothWays P (A.filter (B c))).rank ≤ R) :
    near P U L b p := by
  obtain ⟨c,hc,many⟩ := crowd A C B volume big
  let Y := A.filter (B c)
  have good (x : ↥Y) : allowed U L b x.val ∧ P.q x.val x.val = 0 :=
    valid _ (mem_filter.mp x.property).1
  have off : ∃ x y : ↥Y, x ≠ y ∧ P.q x.val y.val = 0 ∧ P.q y.val x.val = 0 := by
    by_contra! bad
    have eye : bothWays P Y = 1 := by
      ext x y
      rw [Matrix.one_apply]
      by_cases eq : x = y
      · subst y
        simp [bothWays, (good x).2]
      have no : ¬(P.q x.val y.val = 0 ∧ P.q y.val x.val = 0) :=
        fun h => bad x y eq h.1 h.2
      simp [bothWays, eq, no]
    have rk : (bothWays P Y).rank ≤ R := low c hc
    rw [eye, Matrix.rank_one] at rk
    rw [Fintype.card_coe] at rk
    exact (not_le.mpr many) rk
  obtain ⟨x,y,ne,xy,yx⟩ := off
  exact ⟨x.val, y.val, (good x).1, (good y).1, fun e => ne (Subtype.ext e),
    diam c hc x.val y.val (mem_filter.mp x.property).2 (mem_filter.mp y.property).2,
    (good x).2, xy, yx, (good y).2⟩

#print axioms supplyStep
end Ball

end Ternary
