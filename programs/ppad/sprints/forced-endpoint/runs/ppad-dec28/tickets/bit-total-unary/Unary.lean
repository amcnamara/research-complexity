import Conversion
import Affine

namespace UnaryPrice
open TotalCube AffinePartition Finset Function
variable {I J : Type} [DecidableEq I] {U : Finset I} {w : ℕ} {col : J}
abbrev Maps (I J : Type) := Input I → Bits J → Bits J

def agree (D : Finset I) (x y : Input I) := ∀ i ∈ D, y i = x i

/-- At x one fixed data set of size at most w determines the entire
    unary record, including which earlier coordinate will be read. -/
def Records (U : Finset I) (w : ℕ) (S : Maps I J) :=
  ∀ x j, ∃ D ⊆ U, D.card ≤ w ∧ ∃ k, ∃ a : Bool → Bool,
    ∀ y, agree D x y → ∀ t, S y t j = a (t k)

def Colour (col : J) (f : Fn I) (S P : Maps I J) :=
  ∀ x, P x origin = origin ∧ S x origin ≠ origin ∧ P x (S x origin) = origin ∧
    (∀ t, t ≠ origin →
      (¬ (P x (S x t) = t ↔ S x (P x t) = t)) → f x = if t col then 1 else 0)

def Loc (U : Finset I) (w : ℕ) (x : Input I) (g : Input I → Bool) :=
  ∃ D ⊆ U, D.card ≤ w ∧ ∀ y, agree D x y → g y = g x

def Traces (U : Finset I) (w : ℕ) (V : Input I → Bits J) :=
  ∀ x j, Loc U w x (fun y => V y j)

variable {S P : Maps I J} {f : Fn I}

lemma Records.pin_one (hs : Records U w S) (i : I) (b : Bool) :
    Records (U.erase i) w (fun x => S (update x i b)) := by
  intro x j
  obtain ⟨D,hD,hd,k,a,ha⟩ := hs (update x i b) j
  refine ⟨D.erase i, erase_subset_erase i hD, card_erase_le.trans hd, k, a, ?_⟩
  intro y hy
  apply ha
  intro l hl
  by_cases e : l = i
  · subst l; simp
  · simp only [update_of_ne e, hy l (mem_erase.mpr ⟨e,hl⟩)]

omit [DecidableEq I] in
lemma Records.affine (hs : Records U w S) (x : Input I) : Aff (S x) := by
  apply unary
  intro j
  obtain ⟨_,_,_,k,a,ha⟩ := hs x j
  exact ⟨k,a,ha x (fun _ _ => rfl)⟩

lemma Records.follow {V : Input I → Bits J} {n : ℕ}
    (hs : Records U w S) (hv : Traces U n V) :
    Traces U (w+n) (fun y => S y (V y)) := by
  intro x j
  obtain ⟨D,hD,hd,k,a,ha⟩ := hs x j
  obtain ⟨E,hE,he,hk⟩ := hv x k
  refine ⟨D ∪ E, union_subset hD hE, (card_union_le _ _).trans (Nat.add_le_add hd he), ?_⟩
  intro y hy
  have h₁ : agree D x y := fun l hl => hy l (mem_union_left _ hl)
  have h₂ : agree E x y := fun l hl => hy l (mem_union_right _ hl)
  exact (ha y h₁ _).trans ((congrArg a (hk y h₂)).trans (ha x (fun _ _ => rfl) _).symm)

def HasFace (U : Finset I) (h : ℕ) (f : Fn I) :=
  ∃ D ⊆ U, D.card ≤ h ∧ ∃ a z, pin f D a = fun _ => z

lemma collect {x : Input I} {a b c : Input I → Bool} {i j k h : ℕ}
    (ha : Loc U i x a) (hb : Loc U j x b) (hc : Loc U k x c)
    (budget : i+j+k ≤ h)
    (forced : ∀ y, a y = a x → b y = b x → c y = c x → f y = f x) :
    HasFace U h f := by
  obtain ⟨D,sD,lD,eD⟩ := ha
  obtain ⟨E,sE,lE,eE⟩ := hb
  obtain ⟨F,sF,lF,eF⟩ := hc
  refine ⟨D ∪ E ∪ F, union_subset (union_subset sD sE) sF, ?_, x, f x, ?_⟩
  · have p := card_union_le D E
    have q := card_union_le (D ∪ E) F
    omega
  funext y
  unfold pin
  apply forced
  · exact eD _ (fun i hi => if_pos (mem_union_left _ (mem_union_left _ hi)))
  · exact eE _ (fun i hi => if_pos (mem_union_left _ (mem_union_right _ hi)))
  · exact eF _ (fun i hi => if_pos (mem_union_right _ hi))

/-- All settings have the promised colour. Choose a failing coordinate
    if available anywhere. Otherwise use the extra source. -/
theorem one_face (hs : Records U w S) (hp : Records U w P)
    (ok : Colour col f S P) : HasFace U (8*w) f := by
  let u := fun x => S x origin
  let v := fun x => S x (u x)
  let t := fun x => S x (v x)
  have a : Traces U 0 (fun _ => (origin : Bits J)) :=
    fun _ _ => ⟨∅, empty_subset _, le_rfl, fun _ _ => rfl⟩
  have b : Traces U (w+0) u := hs.follow a
  have c : Traces U (w+(w+0)) v := hs.follow b
  have e : Traces U (w+(w+(w+0))) t := hs.follow c
  by_cases first : ∀ x, P x (v x) = u x
  · by_cases second : ∀ x, P x (t x) = v x
    · let z (x : Input I) := tri origin (u x) (v x)
      have claim (x) : f x = if z x col then 1 else 0 := by
        obtain ⟨p0,s0,valid,force⟩ := ok x
        have ps : Aff (P x ∘ S x) := fun a b c =>
          (congrArg (P x) (hs.affine x a b c)).trans (hp.affine x _ _ _)
        have sp : Aff (S x ∘ P x) := fun a b c =>
          (congrArg (S x) (hp.affine x a b c)).trans (hs.affine x _ _ _)
        obtain ⟨nz,out,ni⟩ := extraSource (S x) (P x) ps sp p0 s0 valid (u x) (v x)
          rfl rfl (first x) (second x)
        exact force (z x) nz (fun same => ni (same.mp out))
      let x : Input I := fun _ => false
      refine collect (b x col) (c x col) (a x col) (by omega) ?_
      intro y h1 h2 _
      change u y col = u x col at h1
      change v y col = v x col at h2
      rw [claim y, claim x]
      simp only [z, tri, h1, h2]
    · obtain ⟨x, hx⟩ := not_forall.mp second
      obtain ⟨i, hi⟩ := Function.ne_iff.mp hx
      have sink (y) (ne : P y (t y) i ≠ v y i) :
          f y = if v y col then 1 else 0 := by
        obtain ⟨p0,s0,_,force⟩ := ok y
        have head : S y (P y (v y)) = v y := by rw [first]
        have nz : v y ≠ origin := fun h => s0 (by rwa [h,p0] at head)
        exact force _ nz fun same => ne (congrFun (same.mpr head) i)
      refine collect ((hp.follow e) x i) (c x i) (c x col) (by omega) ?_
      intro y h1 h2 h3
      have ne : P y (t y) i ≠ v y i := fun eq => hi (h1.symm.trans (eq.trans h2))
      change v y col = v x col at h3
      rw [sink y ne, sink x hi, h3]
  · obtain ⟨x,hx⟩ := not_forall.mp first
    obtain ⟨i,hi⟩ := Function.ne_iff.mp hx
    have sink (y) (ne : P y (v y) i ≠ u y i) :
        f y = if u y col then 1 else 0 := by
      obtain ⟨_,s0,valid,force⟩ := ok y
      have head : S y (P y (u y)) = u y := congrArg (S y) valid
      exact force (u y) s0 fun same => ne (congrFun (same.mpr head) i)
    refine collect ((hp.follow c) x i) (b x i) (b x col) (by omega) ?_
    intro y h1 h2 h3
    have ne : P y (v y) i ≠ u y i := fun eq => hi (h1.symm.trans (eq.trans h2))
    change u y col = u x col at h3
    rw [sink y ne, sink x hi, h3]

variable [Fintype I]

theorem short (hs : Records univ w S) (hp : Records univ w P)
    (ok : Colour col f S P) : Short f (8*w) := by
  intro g U reach
  have both : ∃ A B : Maps I J, Records U w A ∧ Records U w B ∧ Colour col g A B := by
    induction reach with
    | start => exact ⟨S,P,hs,hp,ok⟩
    | @step g U i _ _ b ih =>
      obtain ⟨A,B,e,a,c⟩ := ih
      exact ⟨_,_,e.pin_one i b,a.pin_one i b,fun x => c (update x i b)⟩
  obtain ⟨A,B,p,q,r⟩ := both
  exact one_face p q r

theorem price {s l : ℕ} (hs : Records univ w S) (hp : Records univ w P)
    (ok : Colour col f S P) (hw : 0 < w) (r : Rep f s) (small : s < 2^l) :
    ∃ ps : List (Pattern I), ps.length ≤ (Fintype.card I + 1)^((16*w-1)*l) ∧
      ∀ x, (ps.map (fun p => lit p x)).sum = (f x).val := by
  have out := positive r (short hs hp ok) (by omega) small
  rw [show 2*(8*w) = 16*w by omega] at out
  exact out

#print axioms one_face
#print axioms price

end UnaryPrice
