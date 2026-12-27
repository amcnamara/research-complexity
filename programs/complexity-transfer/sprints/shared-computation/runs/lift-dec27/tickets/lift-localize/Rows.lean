import Columns

/-! A row may use any sufficiently spread supporting set. A maximal
fiber in the unsupported rows bounds their mass without a partition. -/
namespace Localize
open Finset

abbrev Row (I M : Type) := I → M
abbrev Table (I M : Type) := I → M → Bool
abbrev Word (I : Type) := I → Bool

variable {I M : Type} [Fintype I] [Fintype M] [DecidableEq I] [DecidableEq M]

def fiber (X : Finset (Row I M)) (J : Finset I) (a : Row I M) :=
  X.filter fun x => ∀ i ∈ J, x i = a i

def Spread (X : Finset (Row I M)) (J : Finset I) (r : ℚ) : Prop :=
  ∀ K, Disjoint J K → ∀ b, mass (fiber X K b) * r^K.card ≤ mass X

def Fixed (X : Finset (Row I M)) (J : Finset I) : Prop :=
  ∀ x ∈ X, ∀ x' ∈ X, ∀ i ∈ J, x i = x' i

lemma capacity (X : Finset (Row I M)) (J : Finset I) (a : Row I M) :
    mass (fiber X J a) * (Fintype.card M : ℚ)^J.card ≤ 1 := by
  let encode : (↥(fiber X J a) × (↥J → M)) → Row I M :=
    fun z i => if h : i ∈ J then z.2 ⟨i,h⟩ else z.1.val i
  have he : Function.Injective encode := by
    rintro ⟨x,u⟩ ⟨y,v⟩ h
    apply Prod.ext
    · apply Subtype.ext
      funext i
      by_cases hi : i ∈ J
      · exact ((mem_filter.mp x.property).2 i hi).trans ((mem_filter.mp y.property).2 i hi).symm
      · simpa [encode,hi] using congrFun h i
    · funext i
      simpa [encode,i.property] using congrFun h i.val
  have hc := Fintype.card_le_of_injective encode he
  rw [Fintype.card_prod, Fintype.card_coe, Fintype.card_fun, Fintype.card_coe] at hc
  have cast : ((fiber X J a).card : ℚ) * (Fintype.card M : ℚ)^J.card ≤
      (Fintype.card (Row I M) : ℚ) := by exact_mod_cast hc
  have pos : 0 < (Fintype.card (Row I M) : ℚ) := by
    exact_mod_cast (Fintype.card_pos_iff.mpr (show Nonempty (Row I M) from ⟨a⟩))
  unfold mass
  rw [mul_right_comm, ← div_eq_mul_inv]
  exact (div_le_iff₀ pos).mpr (by simpa using cast)

variable {r δ : ℚ} {t : ℕ}

lemma scale (hr : 0 ≤ r) {m : ℚ} (hm : r ≤ m) (hp : r^t ≤ δ*m^t)
    {j : ℕ} (hj : t ≤ j) : r^j ≤ δ*m^j := by
  obtain ⟨a, rfl⟩ := Nat.exists_eq_add_of_le hj
  rw [pow_add, pow_add, ← mul_assoc]
  exact mul_le_mul hp (pow_le_pow_left₀ hr hm a) (pow_nonneg hr _) ((pow_nonneg hr t).trans hp)

lemma largeFiber (U : Finset (Row I M)) (hr : 0 ≤ r) (hm : r ≤ Fintype.card M)
    (hd : 0 ≤ δ) (hp : r^t ≤ δ*(Fintype.card M : ℚ)^t) (large : δ < mass U) :
    ∃ (A : Finset (Row I M)) (J : Finset I), A.Nonempty ∧ A ⊆ U ∧ J.card < t ∧
      Fixed A J ∧ Spread A J r := by
  classical
  obtain ⟨x,_⟩ := has_point (hd.trans_lt large)
  let candidates := (univ : Finset (Finset I)).filter
    (fun J => ∃ a, mass U ≤ mass (fiber U J a)*r^J.card)
  have base : ∅ ∈ candidates := mem_filter.mpr ⟨mem_univ _,x,by simp [fiber]⟩
  obtain ⟨J,mem,hmax⟩ := exists_max_image candidates Finset.card ⟨∅,base⟩
  obtain ⟨a,ha⟩ := (mem_filter.mp mem).2
  let A := fiber U J a
  have lower : δ < mass A * r^J.card := large.trans_le ha
  have pos : 0 < mass A := by
    by_contra hz
    exact not_le.mpr (hd.trans_lt lower) (mul_nonpos_of_nonpos_of_nonneg (le_of_not_gt hz) (pow_nonneg hr _))
  refine ⟨A,J,has_point pos,filter_subset _ _,?_,?_,?_⟩
  · by_contra h
    apply not_le.mpr lower
    calc
      _ ≤ mass A * (δ * (Fintype.card M : ℚ)^J.card) :=
        mul_le_mul_of_nonneg_left (scale hr hm hp (le_of_not_gt h)) pos.le
      _ = (mass A * (Fintype.card M : ℚ)^J.card) * δ := by ring
      _ ≤ 1 * δ := mul_le_mul_of_nonneg_right (capacity U J a) hd
      _ = δ := one_mul _
  · intro u hu v hv i hi
    exact ((mem_filter.mp hu).2 i hi).trans ((mem_filter.mp hv).2 i hi).symm
  · intro K hK b
    by_cases ke : K = ∅
    · simp [ke,fiber]
    by_contra bigger
    let c : Row I M := fun i => if i ∈ J then a i else b i
    have sub : fiber A K b ⊆ fiber U (J ∪ K) c := by
      intro u hu
      obtain ⟨huA,huK⟩ := mem_filter.mp hu
      obtain ⟨huU,huJ⟩ := mem_filter.mp huA
      refine mem_filter.mpr ⟨huU,?_⟩
      intro i hi
      by_cases ij : i ∈ J
      · simpa [c,ij] using huJ i ij
      · simpa [c,ij] using huK i ((mem_union.mp hi).resolve_left ij)
    have uok : J ∪ K ∈ candidates := by
      refine mem_filter.mpr ⟨mem_univ _,c,ha.trans ?_⟩
      rw [card_union_of_disjoint hK, add_comm, pow_add, ← mul_assoc]
      exact mul_le_mul_of_nonneg_right
        ((le_of_not_ge bigger).trans (mul_le_mul_of_nonneg_right (mono sub) (pow_nonneg hr _))) (pow_nonneg hr _)
    have impossible := hmax _ uok
    rw [card_union_of_disjoint hK] at impossible
    have := card_pos.mpr (nonempty_iff_ne_empty.mpr ke)
    omega

theorem prune (U : Finset (Row I M)) (hr : 0 ≤ r) (hm : r ≤ Fintype.card M)
    (hd : 0 ≤ δ) (hp : r^t ≤ δ*(Fintype.card M : ℚ)^t) :
    ∃ E : Finset (Row I M), mass E ≤ δ ∧ ∀ x ∈ U, x ∉ E →
      ∃ (A : Finset (Row I M)) (J : Finset I), x ∈ A ∧ A ⊆ U ∧ J.card < t ∧
        Fixed A J ∧ Spread A J r := by
  classical
  let ok := fun x => ∃ (A : Finset (Row I M)) (J : Finset I), x ∈ A ∧ A ⊆ U ∧
    J.card < t ∧ Fixed A J ∧ Spread A J r
  let E := U.filter (fun x => ¬ok x)
  refine ⟨E,?_,fun x hx h => by
    by_contra hn
    exact h (mem_filter.mpr ⟨hx,hn⟩)⟩
  by_contra! bad
  obtain ⟨A,J,⟨x,hx⟩,s,k,f,a⟩ := largeFiber E hr hm hd hp bad
  exact (mem_filter.mp (s hx)).2 ⟨A,J,hx,s.trans (filter_subset _ _),k,f,a⟩

lemma thin {X X' : Finset (Row I M)} {J : Finset I} {s : ℚ}
    (h : Spread X J r) (sub : X' ⊆ X) (half : mass X ≤ 2 * mass X')
    (hs : 0 ≤ s) (hsr : 2*s ≤ r) : Spread X' J s := by
  intro K hK b
  by_cases ke : K = ∅
  · simp [ke,fiber]
  have subK : fiber X' K b ⊆ fiber X K b := by
    intro u hu
    exact mem_filter.mpr ⟨sub (mem_filter.mp hu).1,(mem_filter.mp hu).2⟩
  have hk : 2 * s^K.card ≤ r^K.card := by
    apply le_trans _ (pow_le_pow_left₀ (by linarith : 0 ≤ 2*s) hsr K.card)
    rw [mul_pow]
    exact mul_le_mul_of_nonneg_right
      (le_self_pow₀ (by norm_num) (card_pos.mpr (nonempty_iff_ne_empty.mpr ke)).ne') (pow_nonneg hs _)
  have cut := (mul_le_mul (mono subK) hk (by have := pow_nonneg hs K.card; linarith)
    (nonneg _)).trans ((h K hK b).trans half)
  linarith

#print axioms prune
end Localize
